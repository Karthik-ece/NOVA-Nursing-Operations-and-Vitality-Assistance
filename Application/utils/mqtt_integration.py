"""
N.O.V.A. MQTT integration for the existing nurse-station application.

The Paho MQTT network loop runs in the background. It only puts messages into
a thread-safe queue; the Tk/CustomTkinter main thread drains that queue and
updates SQLite/UI state.
"""
from __future__ import annotations

import json
import os
import queue
import sqlite3
import threading
from datetime import datetime
from typing import Any

from database.database import DB_PATH, get_connection, initialize_database


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_PATH = os.path.join(BASE_DIR, "mqtt_config.json")


def load_config() -> dict[str, Any]:
    defaults = {
        "broker_host": "127.0.0.1",
        "broker_port": 1883,
        "topic": "nova/room_nodes/RN001",
        "client_id": "NOVA_NurseStation",
        "keepalive_seconds": 30,
        "wearable_to_patient": {},
    }
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as file:
            supplied = json.load(file)
        if isinstance(supplied, dict):
            defaults.update(supplied)
    except FileNotFoundError:
        pass
    except Exception as exc:
        print(f"[MQTT] Could not read mqtt_config.json: {exc}")
    return defaults


def _ensure_tables() -> None:
    """Add only integration-specific tables; existing tables/data are preserved."""
    initialize_database()
    connection = get_connection()
    connection.execute("""
        CREATE TABLE IF NOT EXISTS mqtt_wearable_state (
            wearable_id TEXT PRIMARY KEY,
            room_node_id TEXT,
            last_sos INTEGER NOT NULL DEFAULT 0,
            active_sos_id INTEGER,
            last_seen TEXT,
            last_rssi INTEGER,
            last_event TEXT
        )
    """)
    connection.commit()
    connection.close()

    # The current app already uses this table. Ensure it exists without
    # replacing or migrating any existing records.
    connection = sqlite3.connect(DB_PATH)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS sos_alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resident TEXT NOT NULL,
            room TEXT NOT NULL,
            message TEXT,
            triggered_at TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Active',
            acknowledged_at TEXT
        )
    """)
    connection.commit()
    connection.close()


def _resolve_patient(wearable_id: str, config: dict[str, Any]):
    """
    Resolve a wearable only when the user explicitly configured a mapping.
    Mapping value can be a canonical patient_id or an exact patient name.
    """
    mapping = config.get("wearable_to_patient") or {}
    target = mapping.get(wearable_id)
    if target in (None, ""):
        return None

    connection = get_connection()
    row = None
    if isinstance(target, int) or (isinstance(target, str) and target.strip().isdigit()):
        row = connection.execute(
            "SELECT patient_id, name, COALESCE(room, '') FROM patients WHERE patient_id=?",
            (int(target),),
        ).fetchone()
    else:
        row = connection.execute(
            "SELECT patient_id, name, COALESCE(room, '') FROM patients "
            "WHERE lower(name)=lower(?) ORDER BY patient_id LIMIT 1",
            (str(target).strip(),),
        ).fetchone()
    connection.close()
    return row


def _as_bool(value):
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value != 0
    if isinstance(value, str):
        value = value.strip().lower()
        if value in {"1", "true", "yes", "on", "sos", "active"}:
            return True
        if value in {"0", "false", "no", "off", "normal", "clear", "cleared"}:
            return False
    return None


def _extract_wearables(payload: bytes | str, topic: str):
    """
    Accept the current room-node JSON format and a few common variants.
    Returns normalized records with wearable_id, sos, event, room_node_id, rssi.
    """
    text = payload.decode("utf-8", errors="replace") if isinstance(payload, bytes) else str(payload)
    text = text.strip()
    if not text:
        return []

    try:
        obj = json.loads(text)
    except json.JSONDecodeError:
        # Compatibility fallback for a plain-text test payload such as
        # NOVA|SOS=1. Normal room-node integration should publish JSON.
        if "SOS=" in text.upper():
            right = text.upper().split("SOS=", 1)[1].strip().split()[0].strip("|,;}")
            status = _as_bool(right)
            if status is not None:
                return [{
                    "wearable_id": "W001",
                    "sos": status,
                    "event": "SOS" if status else "NORMAL",
                    "room_node_id": _room_from_topic(topic),
                    "rssi": None,
                }]
        print(f"[MQTT] Ignored non-JSON payload on {topic}: {text[:160]}")
        return []

    if not isinstance(obj, dict):
        return []

    room_node_id = str(obj.get("room_node_id") or _room_from_topic(topic) or "RN001")
    items = obj.get("wearables")
    if not isinstance(items, list):
        # Also accept a single wearable object as the root JSON object.
        items = [obj]

    normalized = []
    for item in items:
        if not isinstance(item, dict):
            continue
        wearable_id = item.get("wearable_id") or item.get("device_id") or item.get("id")
        if not wearable_id:
            continue
        event = str(item.get("event") or item.get("status") or "").strip().upper()
        sos = _as_bool(item.get("sos"))
        if sos is None:
            if event in {"SOS", "EMERGENCY", "SOS_ON", "SOS=1"}:
                sos = True
            elif event in {"NORMAL", "SOS_OFF", "CLEAR", "CLEARED", "SOS=0"}:
                sos = False
            else:
                # Ignore unrelated wearable events; do not infer a clear state.
                continue
        rssi = item.get("rssi")
        try:
            rssi = int(rssi) if rssi is not None else None
        except (TypeError, ValueError):
            rssi = None
        normalized.append({
            "wearable_id": str(wearable_id).strip(),
            "sos": bool(sos),
            "event": event or ("SOS" if sos else "NORMAL"),
            "room_node_id": str(item.get("room_node_id") or room_node_id),
            "rssi": rssi,
        })
    return normalized


def _room_from_topic(topic: str) -> str:
    parts = (topic or "").split("/")
    return parts[-1] if parts and parts[-1].startswith("RN") else "RN001"


def process_wearable_record(record: dict[str, Any], config: dict[str, Any]) -> str:
    """
    Apply an SOS state transition transactionally. Repeated ON packets do not
    create duplicate SOS records. SOS OFF updates the message but leaves the
    alert active for nurse acknowledgement (safer than silently dismissing it).
    """
    _ensure_tables()
    wearable_id = str(record["wearable_id"]).strip()
    if not wearable_id:
        return "ignored"
    now = datetime.now()
    now_db = now.strftime("%Y-%m-%d %H:%M:%S")
    now_display = now.strftime("%d/%m/%Y %I:%M:%S %p")
    sos_now = bool(record["sos"])
    room_node = str(record.get("room_node_id") or "RN001")
    rssi = record.get("rssi")
    event = str(record.get("event") or ("SOS" if sos_now else "NORMAL"))

    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "SELECT last_sos, active_sos_id FROM mqtt_wearable_state WHERE wearable_id=?",
        (wearable_id,),
    )
    previous = cursor.fetchone()
    previous_sos = bool(previous[0]) if previous else False
    active_sos_id = previous[1] if previous else None

    # Persist latest seen information regardless of whether this is a transition.
    cursor.execute("""
        INSERT INTO mqtt_wearable_state
            (wearable_id, room_node_id, last_sos, active_sos_id, last_seen, last_rssi, last_event)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(wearable_id) DO UPDATE SET
            room_node_id=excluded.room_node_id,
            last_seen=excluded.last_seen,
            last_rssi=excluded.last_rssi,
            last_event=excluded.last_event
    """, (wearable_id, room_node, int(previous_sos), active_sos_id, now_db, rssi, event))

    outcome = "status"
    if sos_now and not previous_sos:
        patient = _resolve_patient(wearable_id, config)
        if patient:
            patient_id, resident_name, patient_room = patient
            resident_label = resident_name
            room_label = patient_room or room_node
        else:
            patient_id = None
            resident_label = f"Unmapped wearable {wearable_id}"
            room_label = room_node

        details = f"BLE SOS from {wearable_id}; room node {room_node}"
        if rssi is not None:
            details += f"; RSSI {rssi} dBm"
        details += "; SOS signal is ON"

        cursor.execute("""
            INSERT INTO sos_alerts (resident, room, message, triggered_at, status)
            VALUES (?, ?, ?, ?, 'Active')
        """, (resident_label, room_label, details, now_display))
        new_sos_id = cursor.lastrowid

        # Only add a canonical patient event when an explicit mapping exists.
        if patient_id is not None:
            cursor.execute("""
                INSERT INTO events (patient_id, event_type, zone, timestamp, status)
                VALUES (?, ?, ?, ?, 'Active')
            """, (patient_id, f"SOS from {wearable_id} (SOS #{new_sos_id})", room_label, now_db))

        cursor.execute("""
            UPDATE mqtt_wearable_state
            SET last_sos=1, active_sos_id=?, last_seen=?, last_rssi=?, last_event=?
            WHERE wearable_id=?
        """, (new_sos_id, now_db, rssi, event, wearable_id))
        outcome = f"SOS_ON:{new_sos_id}"

    elif not sos_now and previous_sos:
        # Keep the emergency active until a nurse acknowledges it, but preserve
        # that the physical signal returned to OFF.
        if active_sos_id is not None:
            row = cursor.execute(
                "SELECT message, status FROM sos_alerts WHERE id=?",
                (active_sos_id,),
            ).fetchone()
            if row and row[1] == "Active":
                existing_message = row[0] or ""
                if "signal returned to OFF" not in existing_message.lower():
                    updated_message = existing_message + f"; SOS signal returned to OFF at {now_display}"
                    cursor.execute(
                        "UPDATE sos_alerts SET message=? WHERE id=?",
                        (updated_message, active_sos_id),
                    )
            # If nurse already acknowledged this alert, leave its history unchanged.
        cursor.execute("""
            UPDATE mqtt_wearable_state
            SET last_sos=0, active_sos_id=NULL, last_seen=?, last_rssi=?, last_event=?
            WHERE wearable_id=?
        """, (now_db, rssi, event, wearable_id))
        outcome = "SOS_OFF"

    else:
        # First-ever OFF message should create state but no alert.
        cursor.execute("""
            UPDATE mqtt_wearable_state
            SET last_sos=?, last_seen=?, last_rssi=?, last_event=?
            WHERE wearable_id=?
        """, (int(sos_now), now_db, rssi, event, wearable_id))
        outcome = "unchanged"

    connection.commit()
    connection.close()
    return outcome


class NOVAMQTTService:
    """MQTT subscriber that hands events to the UI thread through a queue."""

    def __init__(self, config=None):
        self.config = config or load_config()
        self.queue = queue.Queue()
        self.client = None
        self.started = False
        self._mqtt_module = None

    def start(self):
        if self.started:
            return
        self.started = True
        try:
            import paho.mqtt.client as mqtt
            self._mqtt_module = mqtt
        except ImportError:
            self.queue.put(("error", "Missing dependency: paho-mqtt. Install it with: py -m pip install paho-mqtt"))
            return

        try:
            try:
                client = mqtt.Client(
                    callback_api_version=mqtt.CallbackAPIVersion.VERSION1,
                    client_id=str(self.config.get("client_id", "NOVA_NurseStation")),
                )
            except (AttributeError, TypeError):
                client = mqtt.Client(client_id=str(self.config.get("client_id", "NOVA_NurseStation")))

            client.on_connect = self._on_connect
            client.on_disconnect = self._on_disconnect
            client.on_message = self._on_message
            self.client = client
            host = str(self.config.get("broker_host", "127.0.0.1"))
            port = int(self.config.get("broker_port", 1883))
            keepalive = int(self.config.get("keepalive_seconds", 30))
            client.reconnect_delay_set(min_delay=1, max_delay=30)
            client.connect_async(host, port, keepalive)
            client.loop_start()
            self.queue.put(("status", f"Connecting to MQTT broker {host}:{port}"))
        except Exception as exc:
            self.queue.put(("error", f"Could not start MQTT client: {exc}"))

    def _on_connect(self, client, userdata, flags, rc, *extra):
        # Works with Paho callback API v1 and v2 when configured for VERSION1.
        if hasattr(rc, "value"):
            rc_value = rc.value
        else:
            rc_value = rc
        if rc_value == 0:
            topic = str(self.config.get("topic", "nova/room_nodes/RN001"))
            client.subscribe(topic, qos=0)
            self.queue.put(("status", f"Connected to MQTT; subscribed to {topic}"))
        else:
            self.queue.put(("error", f"MQTT connection refused (code {rc_value})"))

    def _on_disconnect(self, client, userdata, rc, *extra):
        code = rc.value if hasattr(rc, "value") else rc
        if code:
            self.queue.put(("status", f"MQTT disconnected (code {code}); retrying"))

    def _on_message(self, client, userdata, message):
        self.queue.put(("message", message.topic, bytes(message.payload)))

    def stop(self):
        if self.client is not None:
            try:
                self.client.disconnect()
                self.client.loop_stop()
            except Exception:
                pass
        self.started = False
