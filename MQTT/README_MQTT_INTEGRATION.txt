# N.O.V.A. Nurse Station — MQTT-integrated build

## What was added

- `utils/mqtt_integration.py`: MQTT subscriber, payload parser, SOS transition handling, and safe SQLite writes.
- `mqtt_config.json`: MQTT broker/topic settings and an optional wearable-to-patient mapping.
- `requirements.txt`: Python dependencies.
- `run_nova.bat`: Windows launcher that uses the active Python environment.

The existing screens and database were retained. The integration adds one SQLite table named `mqtt_wearable_state`; it does not recreate or replace `nova.db`.

## How the flow works

1. The Room Node publishes on `nova/room_nodes/RN001`.
2. The nurse-station app subscribes to that topic at `127.0.0.1:1883` by default.
3. MQTT callbacks enqueue messages; the CustomTkinter main thread parses them and writes state to SQLite.
4. A new SOS OFF→ON transition creates one row in the existing `sos_alerts` table. Repeated ON messages do not create duplicate alerts.
5. When the wearable changes ON→OFF, the alert message is updated to say the physical SOS signal returned to OFF. The alert remains active until a nurse acknowledges it, so the emergency is not silently dismissed.
6. If a wearable has an explicit mapping, a corresponding canonical `events` row is also created.

## Run on Windows

1. Extract the ZIP to a normal folder (not inside the ZIP preview).
2. Ensure Mosquitto is running on the same laptop and listening on port `1883`.
3. Open Command Prompt in this folder.
4. Install dependencies:

   ```bat
   py -m pip install -r requirements.txt
   ```

5. Start the app:

   ```bat
   py main.py
   ```

   Or double-click `run_nova.bat`.

Keep Mosquitto running while testing. The app's default broker is `127.0.0.1`, port `1883`, topic `nova/room_nodes/RN001`.

## Patient/wearable mapping — important

The supplied database has patient records, but it has no wearable/device-to-patient mapping table. To avoid guessing which resident owns W001, the default config leaves `wearable_to_patient` empty.

Open `mqtt_config.json` and explicitly map a wearable ID to the correct existing patient ID (or exact patient name) only after confirming the assignment. For example, if you have verified that wearable W001 belongs to patient ID 1:

```json
"wearable_to_patient": {
  "W001": 1
}
```

This is an example only; do not use patient ID 1 unless that is the real assignment. The patient ID/name must already exist in the `patients` table. Without a mapping, SOS still appears in Alerts as `Unmapped wearable W001`, with the room-node ID and RSSI included in the message; no patient is invented.

## Expected test

1. Start Mosquitto.
2. Run the app with `py main.py`.
3. Confirm the console prints `[MQTT] Connected to MQTT; subscribed to nova/room_nodes/RN001`.
4. Press the wearable SOS button.
5. Confirm an SOS alert appears in the app's Alerts screen and an in-app notification appears.
6. Keep the button pressed while repeated MQTT messages arrive: there should be only one alert for that ON period.
7. Release/turn SOS off: the alert message should record that the signal returned to OFF, but the nurse must still acknowledge it.
8. Trigger SOS again after OFF: a new alert should be created.

## Troubleshooting

- `Missing dependency: paho-mqtt`: run `py -m pip install paho-mqtt`.
- Connection refused / MQTT not connected: verify Mosquitto is running and listening on `127.0.0.1:1883`.
- No MQTT message in the app: check MQTTX's actual topic and payload. The app subscribes to `nova/room_nodes/RN001`; edit `mqtt_config.json` if firmware uses a different topic, then restart the app.
- Message is logged but no SOS is created: inspect the actual JSON. The parser supports the room-node JSON `wearables` array, a single-wearable JSON object, and plain-text `NOVA|SOS=0/1` fallback.
- No patient name appears: configure the verified mapping in `mqtt_config.json`; the app intentionally does not guess patient ownership.

## Safety note

This is an academic prototype, not a certified medical emergency system. Test alerts with the nurse station visible and do not rely on it as the sole means of requesting urgent help.

## Fix included in this build

The main window now includes `poll_mqtt_queue()` and `on_close()`. These methods were missing in the previous ZIP and caused the AttributeError on startup. The queue handler processes MQTT status/error/message items on the CustomTkinter UI thread, writes normalized SOS transitions to SQLite, refreshes the Alerts screen when visible, and displays a notification for each new SOS ON transition. The close handler stops the MQTT service before closing the window.
