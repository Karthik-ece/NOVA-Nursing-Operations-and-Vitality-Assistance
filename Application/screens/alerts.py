import customtkinter as ctk

from utils.alert_db import get_alerts, resolve_alert
from utils.sos_db import (
    get_active_sos_alerts,
    get_acknowledged_sos,
    acknowledge_sos
)
from utils.medication_db import get_medications
from utils.alert_system import sync_alerts


class Alerts(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(
            parent,
            fg_color="#F5F7FA"
        )

        # =====================================================
        # HEADER
        # =====================================================

        header = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        header.pack(
            fill="x",
            padx=30,
            pady=(25, 5)
        )

        title_frame = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )
        title_frame.pack(side="left")

        ctk.CTkLabel(
            title_frame,
            text="Alerts & Notifications",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            ),
            text_color="#111827"
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_frame,
            text="Monitor emergencies, medication alerts and system notifications",
            font=ctk.CTkFont(
                size=13
            ),
            text_color="#6B7280"
        ).pack(
            anchor="w",
            pady=(2, 0)
        )

        ctk.CTkButton(
            header,
            text="↻  Refresh",
            width=115,
            height=40,
            corner_radius=8,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            ),
            command=self.refresh_alerts
        ).pack(
            side="right"
        )

        # =====================================================
        # SUMMARY BAR
        # =====================================================

        self.summary_frame = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=10,
            border_width=1,
            border_color="#E5E7EB"
        )

        self.summary_frame.pack(
            fill="x",
            padx=30,
            pady=(12, 5)
        )

        self.summary_label = ctk.CTkLabel(
            self.summary_frame,
            text="Checking alerts...",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            ),
            text_color="#4B5563"
        )

        self.summary_label.pack(
            side="left",
            padx=16,
            pady=12
        )

        self.status_label = ctk.CTkLabel(
            self.summary_frame,
            text="",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            corner_radius=6
        )

        self.status_label.pack(
            side="right",
            padx=16,
            pady=8
        )

        # =====================================================
        # ALERT LIST
        # =====================================================

        self.alert_list = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color="#CBD5E1",
            scrollbar_button_hover_color="#94A3B8"
        )

        self.alert_list.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(10, 20)
        )

        self.display_alerts()

    # =========================================================
    # DISPLAY ALL ALERTS
    # =========================================================

    def display_alerts(self):

        # -----------------------------------------------------
        # SYNC MEDICATION ALERTS
        # -----------------------------------------------------

        medications = get_medications()

        sync_alerts(
            medications
        )

        # -----------------------------------------------------
        # CLEAR OLD CONTENT
        # -----------------------------------------------------

        for widget in self.alert_list.winfo_children():
            widget.destroy()

        # =====================================================
        # GET ALERT DATA
        # =====================================================

        active_sos = get_active_sos_alerts()

        alerts = get_alerts()

        active_alerts = []

        for alert in alerts:

            if alert.get("status") == "Active":
                active_alerts.append(alert)

        acknowledged_sos = get_acknowledged_sos()

        # =====================================================
        # UPDATE SUMMARY
        # =====================================================

        total_active = (
            len(active_sos)
            + len(active_alerts)
        )

        if total_active == 0:

            self.summary_label.configure(
                text="No active alerts"
            )

            self.status_label.configure(
                text="  ✓ ALL CLEAR  ",
                text_color="#047857",
                fg_color="#D1FAE5"
            )

        else:

            self.summary_label.configure(
                text=(
                    f"{total_active} active "
                    f"alert"
                    f"{'s' if total_active != 1 else ''}"
                )
            )

            if active_sos:

                self.status_label.configure(
                    text="  🚨 SOS REQUIRES ATTENTION  ",
                    text_color="#B91C1C",
                    fg_color="#FEE2E2"
                )

            else:

                self.status_label.configure(
                    text="  ⚠ ATTENTION REQUIRED  ",
                    text_color="#B45309",
                    fg_color="#FEF3C7"
                )

        # =====================================================
        # ACTIVE SOS
        # =====================================================

        if active_sos:

            self.create_section_header(
                "🚨 ACTIVE SOS ALERTS",
                "#B91C1C",
                "Immediate attention required"
            )

            for sos in active_sos:

                self.create_sos_card(
                    sos
                )

        # =====================================================
        # NORMAL ACTIVE ALERTS
        # =====================================================

        if active_alerts:

            self.create_section_header(
                "⚠  MEDICATION & SYSTEM ALERTS",
                "#374151",
                "Review and resolve active notifications"
            )

            for alert in active_alerts:

                self.create_alert_card(
                    alert
                )

        # =====================================================
        # SOS HISTORY
        # =====================================================

        if acknowledged_sos:

            self.create_section_header(
                "📜 SOS HISTORY",
                "#374151",
                "Previously acknowledged emergency events"
            )

            for sos in acknowledged_sos:

                self.create_sos_history_card(
                    sos
                )

        # =====================================================
        # ALL CLEAR
        # =====================================================

        if (
            not active_sos
            and not active_alerts
            and not acknowledged_sos
        ):

            self.create_empty_state()

    # =========================================================
    # SECTION HEADER
    # =========================================================

    def create_section_header(
        self,
        title,
        color,
        subtitle
    ):

        section_frame = ctk.CTkFrame(
            self.alert_list,
            fg_color="transparent"
        )

        section_frame.pack(
            fill="x",
            padx=5,
            pady=(12, 7)
        )

        ctk.CTkLabel(
            section_frame,
            text=title,
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            ),
            text_color=color
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            section_frame,
            text=subtitle,
            font=ctk.CTkFont(
                size=11
            ),
            text_color="#9CA3AF"
        ).pack(
            anchor="w",
            pady=(2, 0)
        )

    # =========================================================
    # EMPTY STATE
    # =========================================================

    def create_empty_state(self):

        empty_card = ctk.CTkFrame(
            self.alert_list,
            fg_color="#FFFFFF",
            corner_radius=14,
            border_width=1,
            border_color="#D1FAE5"
        )

        empty_card.pack(
            fill="x",
            padx=5,
            pady=25
        )

        icon_frame = ctk.CTkFrame(
            empty_card,
            width=64,
            height=64,
            corner_radius=32,
            fg_color="#ECFDF5"
        )

        icon_frame.pack(
            pady=(30, 12)
        )

        icon_frame.pack_propagate(False)

        ctk.CTkLabel(
            icon_frame,
            text="✓",
            font=ctk.CTkFont(
                size=30,
                weight="bold"
            ),
            text_color="#059669"
        ).place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        ctk.CTkLabel(
            empty_card,
            text="All Clear",
            font=ctk.CTkFont(
                size=20,
                weight="bold"
            ),
            text_color="#047857"
        ).pack(
            pady=(0, 4)
        )

        ctk.CTkLabel(
            empty_card,
            text="There are no active alerts or SOS emergencies.",
            font=ctk.CTkFont(
                size=13
            ),
            text_color="#6B7280"
        ).pack(
            pady=(0, 30)
        )

    # =========================================================
    # ACTIVE SOS CARD
    # =========================================================

    def create_sos_card(self, sos):

        card = ctk.CTkFrame(
            self.alert_list,
            fg_color="#FFFFFF",
            corner_radius=14,
            border_width=2,
            border_color="#EF4444"
        )

        card.pack(
            fill="x",
            padx=5,
            pady=7
        )

        # -----------------------------------------------------
        # TOP HEADER
        # -----------------------------------------------------

        top_frame = ctk.CTkFrame(
            card,
            fg_color="#FEF2F2",
            corner_radius=10
        )

        top_frame.pack(
            fill="x",
            padx=8,
            pady=8
        )

        ctk.CTkLabel(
            top_frame,
            text="🚨  SOS EMERGENCY",
            font=ctk.CTkFont(
                size=17,
                weight="bold"
            ),
            text_color="#B91C1C"
        ).pack(
            side="left",
            padx=12,
            pady=10
        )

        ctk.CTkLabel(
            top_frame,
            text="  ACTIVE  ",
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color="#FFFFFF",
            fg_color="#DC2626",
            corner_radius=5
        ).pack(
            side="right",
            padx=12
        )

        # -----------------------------------------------------
        # RESIDENT
        # -----------------------------------------------------

        self.create_sos_info(
            card,
            "RESIDENT",
            sos.get("resident", "")
        )

        self.create_sos_info(
            card,
            "ROOM",
            sos.get("room", "")
        )

        self.create_sos_info(
            card,
            "EMERGENCY MESSAGE",
            sos.get("message", ""),
            wraplength=850
        )

        self.create_sos_info(
            card,
            "TRIGGERED",
            sos.get("triggered_at", "")
        )

        # -----------------------------------------------------
        # ACTION
        # -----------------------------------------------------

        action_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        action_frame.pack(
            fill="x",
            padx=18,
            pady=(5, 16)
        )

        ctk.CTkButton(
            action_frame,
            text="✓  Acknowledge SOS",
            width=175,
            height=38,
            corner_radius=8,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            command=lambda sos_id=sos["id"]:
                self.acknowledge_selected_sos(
                    sos_id
                )
        ).pack(
            side="right"
        )

    # =========================================================
    # SOS INFO
    # =========================================================

    def create_sos_info(
        self,
        parent,
        label,
        value,
        wraplength=850
    ):

        frame = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )

        frame.pack(
            fill="x",
            padx=20,
            pady=5
        )

        ctk.CTkLabel(
            frame,
            text=label,
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color="#9CA3AF"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            frame,
            text=str(value),
            font=ctk.CTkFont(
                size=14,
                weight="bold"
                if label == "RESIDENT"
                else "normal"
            ),
            text_color="#374151",
            wraplength=wraplength,
            justify="left"
        ).pack(
            anchor="w",
            pady=(2, 0)
        )

    # =========================================================
    # SOS HISTORY CARD
    # =========================================================

    def create_sos_history_card(self, sos):

        card = ctk.CTkFrame(
            self.alert_list,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#D1D5DB"
        )

        card.pack(
            fill="x",
            padx=5,
            pady=6
        )

        # -----------------------------------------------------
        # HEADER
        # -----------------------------------------------------

        header = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            padx=18,
            pady=(14, 7)
        )

        ctk.CTkLabel(
            header,
            text="✓  SOS Acknowledged",
            font=ctk.CTkFont(
                size=15,
                weight="bold"
            ),
            text_color="#047857"
        ).pack(
            side="left"
        )

        ctk.CTkLabel(
            header,
            text="  RESOLVED  ",
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color="#047857",
            fg_color="#D1FAE5",
            corner_radius=5
        ).pack(
            side="right"
        )

        # -----------------------------------------------------
        # INFORMATION
        # -----------------------------------------------------

        self.create_history_info(
            card,
            "Resident",
            sos.get("resident", "")
        )

        self.create_history_info(
            card,
            "Room",
            sos.get("room", "")
        )

        self.create_history_info(
            card,
            "Message",
            sos.get("message", "")
        )

        self.create_history_info(
            card,
            "Triggered",
            sos.get("triggered_at", "")
        )

        self.create_history_info(
            card,
            "Acknowledged",
            sos.get("acknowledged_at", ""),
            final=True
        )

    # =========================================================
    # HISTORY INFO
    # =========================================================

    def create_history_info(
        self,
        parent,
        label,
        value,
        final=False
    ):

        frame = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )

        frame.pack(
            fill="x",
            padx=18,
            pady=(3, 0 if final else 4)
        )

        ctk.CTkLabel(
            frame,
            text=label.upper(),
            font=ctk.CTkFont(
                size=9,
                weight="bold"
            ),
            text_color="#9CA3AF"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            frame,
            text=str(value),
            font=ctk.CTkFont(
                size=13
            ),
            text_color=(
                "#047857"
                if label == "Acknowledged"
                else "#374151"
            ),
            wraplength=850,
            justify="left"
        ).pack(
            anchor="w",
            pady=(2, 0)
        )

        if final:

            ctk.CTkFrame(
                parent,
                height=10,
                fg_color="transparent"
            ).pack()

    # =========================================================
    # NORMAL ALERT CARD
    # =========================================================

    def create_alert_card(self, alert):

        alert_type = alert.get(
            "alert_type",
            alert.get(
                "type",
                "warning"
            )
        )

        # -----------------------------------------------------
        # ALERT STYLE
        # -----------------------------------------------------

        if alert_type == "critical":

            background = "#FEF2F2"
            border = "#FCA5A5"
            title_color = "#B91C1C"
            badge_background = "#DC2626"
            badge_text = "CRITICAL"
            icon = "🚨"

        elif alert_type == "warning":

            background = "#FFFBEB"
            border = "#FCD34D"
            title_color = "#B45309"
            badge_background = "#D97706"
            badge_text = "WARNING"
            icon = "⚠"

        elif alert_type == "due":

            background = "#FFF7ED"
            border = "#FDBA74"
            title_color = "#C2410C"
            badge_background = "#EA580C"
            badge_text = "DUE NOW"
            icon = "⏰"

        elif alert_type == "expiry":

            background = "#F5F3FF"
            border = "#C4B5FD"
            title_color = "#6D28D9"
            badge_background = "#7C3AED"
            badge_text = "EXPIRY"
            icon = "📅"

        else:

            background = "#EFF6FF"
            border = "#93C5FD"
            title_color = "#1D4ED8"
            badge_background = "#2563EB"
            badge_text = "INFO"
            icon = "ℹ"

        # -----------------------------------------------------
        # CARD
        # -----------------------------------------------------

        card = ctk.CTkFrame(
            self.alert_list,
            fg_color=background,
            corner_radius=12,
            border_width=1,
            border_color=border
        )

        card.pack(
            fill="x",
            padx=5,
            pady=6
        )

        # -----------------------------------------------------
        # HEADER
        # -----------------------------------------------------

        header = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            padx=18,
            pady=(14, 5)
        )

        ctk.CTkLabel(
            header,
            text=(
                icon
                + "  "
                + str(
                    alert.get(
                        "title",
                        "Alert"
                    )
                )
            ),
            font=ctk.CTkFont(
                size=16,
                weight="bold"
            ),
            text_color=title_color
        ).pack(
            side="left"
        )

        ctk.CTkLabel(
            header,
            text=f"  {badge_text}  ",
            font=ctk.CTkFont(
                size=9,
                weight="bold"
            ),
            text_color="#FFFFFF",
            fg_color=badge_background,
            corner_radius=5
        ).pack(
            side="right"
        )

        # -----------------------------------------------------
        # MESSAGE
        # -----------------------------------------------------

        ctk.CTkLabel(
            card,
            text=str(
                alert.get(
                    "message",
                    ""
                )
            ),
            font=ctk.CTkFont(
                size=14
            ),
            text_color="#374151",
            wraplength=900,
            justify="left"
        ).pack(
            anchor="w",
            padx=18,
            pady=(3, 7)
        )

        # -----------------------------------------------------
        # CREATED TIME
        # -----------------------------------------------------

        ctk.CTkLabel(
            card,
            text=(
                "Created  •  "
                + str(
                    alert.get(
                        "created_at",
                        ""
                    )
                )
            ),
            font=ctk.CTkFont(
                size=11
            ),
            text_color="#6B7280"
        ).pack(
            anchor="w",
            padx=18,
            pady=(0, 10)
        )

        # -----------------------------------------------------
        # ACTION
        # -----------------------------------------------------

        action_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        action_frame.pack(
            fill="x",
            padx=18,
            pady=(0, 14)
        )

        ctk.CTkButton(
            action_frame,
            text="✓  Resolve Alert",
            width=145,
            height=35,
            corner_radius=7,
            fg_color="#059669",
            hover_color="#047857",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            command=lambda alert_id=alert["id"]:
                self.resolve_selected_alert(
                    alert_id
                )
        ).pack(
            side="right"
        )

    # =========================================================
    # ACKNOWLEDGE SOS
    # =========================================================

    def acknowledge_selected_sos(
        self,
        sos_id
    ):

        acknowledge_sos(
            sos_id
        )

        self.display_alerts()

    # =========================================================
    # RESOLVE NORMAL ALERT
    # =========================================================

    def resolve_selected_alert(
        self,
        alert_id
    ):

        resolve_alert(
            alert_id
        )

        self.display_alerts()

    # =========================================================
    # REFRESH
    # =========================================================

    def refresh_alerts(self):

        self.display_alerts()