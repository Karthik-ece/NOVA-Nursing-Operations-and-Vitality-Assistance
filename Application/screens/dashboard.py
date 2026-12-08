import customtkinter as ctk
from datetime import datetime

from utils.event_data import events
from utils.medication_db import get_medications
from utils.resident_db import get_residents
from utils.voice import speak
from utils.alert_system import get_active_alerts
from utils.sos_db import get_active_sos_alerts


class Dashboard(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(parent)

        self.configure(
            fg_color="#F5F7FA"
        )

        self.auto_refresh_job = None
        self.time_refresh_job = None

        self.cards = {}

        self.residents_data = []
        self.medication_data = []
        self.alerts_data = []

        self.resident_count = 0
        self.medicines_due_today = 0
        self.low_stock_items = 0
        self.active_alerts = 0

        # =====================================================
        # MAIN CONTAINER
        # =====================================================

        self.container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.container.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        # =====================================================
        # HEADER
        # =====================================================

        header = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            pady=(0, 2)
        )

        title_area = ctk.CTkFrame(
            header,
            fg_color="transparent"
        )

        title_area.pack(
            side="left"
        )

        ctk.CTkLabel(
            title_area,
            text="Nurse Station Dashboard",
            font=ctk.CTkFont(
                size=27,
                weight="bold"
            ),
            text_color="#111827"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            title_area,
            text="N.O.V.A. — Nursing Operations & Vital Assistance",
            font=ctk.CTkFont(
                size=13
            ),
            text_color="#6B7280"
        ).pack(
            anchor="w",
            pady=(3, 0)
        )

        ctk.CTkButton(
            header,
            text="🔊 Read Dashboard",
            width=155,
            height=38,
            corner_radius=8,
            fg_color="#D1FAE5",
            hover_color="#A7F3D0",
            text_color="#047857",
            command=self.read_dashboard
        ).pack(
            side="right",
            pady=5
        )

        # =====================================================
        # DATE / TIME
        # =====================================================

        self.time_label = ctk.CTkLabel(
            self.container,
            text="",
            font=ctk.CTkFont(
                size=13
            ),
            text_color="#6B7280"
        )

        self.time_label.pack(
            anchor="w",
            pady=(2, 12)
        )

        self.update_time()

        # =====================================================
        # SOS ALERT BANNER
        # =====================================================

        self.sos_frame = ctk.CTkFrame(
            self.container,
            fg_color="#ECFDF5",
            corner_radius=10,
            border_width=1,
            border_color="#A7F3D0"
        )

        self.sos_frame.pack(
            fill="x",
            pady=(2, 18)
        )

        self.sos_label = ctk.CTkLabel(
            self.sos_frame,
            text="✓  SOS STATUS: No active emergency alerts",
            font=ctk.CTkFont(
                size=15,
                weight="bold"
            ),
            text_color="#047857"
        )

        self.sos_label.pack(
            anchor="w",
            padx=18,
            pady=14
        )

        # =====================================================
        # SUMMARY SECTION
        # =====================================================

        ctk.CTkLabel(
            self.container,
            text="Facility Overview",
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            ),
            text_color="#1F2937"
        ).pack(
            anchor="w",
            pady=(0, 10)
        )

        self.cards_frame = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )

        self.cards_frame.pack(
            fill="x",
            pady=(0, 5)
        )

        self.cards_frame.grid_columnconfigure(
            0,
            weight=1
        )

        self.cards_frame.grid_columnconfigure(
            1,
            weight=1
        )

        self.cards_frame.grid_columnconfigure(
            2,
            weight=1
        )

        self.cards_frame.grid_columnconfigure(
            3,
            weight=1
        )

        self.cards["Active Alerts"] = self.create_card(
            self.cards_frame,
            "ACTIVE ALERTS",
            "0",
            0
        )

        self.cards["Residents"] = self.create_card(
            self.cards_frame,
            "RESIDENTS",
            "0",
            1
        )

        self.cards["Medicines Due Today"] = self.create_card(
            self.cards_frame,
            "MEDICINES DUE",
            "0",
            2
        )

        self.cards["Low Stock Items"] = self.create_card(
            self.cards_frame,
            "LOW STOCK ITEMS",
            "0",
            3
        )

        # =====================================================
        # BOTTOM AREA
        # =====================================================

        bottom = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )

        bottom.pack(
            fill="both",
            expand=True,
            pady=(18, 0)
        )

        # =====================================================
        # RECENT EVENTS
        # =====================================================

        self.recent_frame = ctk.CTkFrame(
            bottom,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#E5E7EB"
        )

        self.recent_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 8)
        )

        # =====================================================
        # UPCOMING MEDICINES
        # =====================================================

        self.schedule_frame = ctk.CTkFrame(
            bottom,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#E5E7EB"
        )

        self.schedule_frame.pack(
            side="right",
            fill="both",
            expand=True,
            padx=(8, 0)
        )

        # =====================================================
        # FIRST LOAD
        # =====================================================

        self.refresh_dashboard()

        # =====================================================
        # START AUTO REFRESH
        # =====================================================

        self.start_auto_refresh()

    # =========================================================
    # LOAD DATABASE DATA
    # =========================================================

    def load_database_data(self):

        self.residents_data = get_residents()

        self.medication_data = get_medications()

        self.alerts_data = get_active_alerts(
            self.medication_data
        )

        self.update_dashboard_data()

    # =========================================================
    # CALCULATE DASHBOARD DATA
    # =========================================================

    def update_dashboard_data(self):

        self.resident_count = len(
            self.residents_data
        )

        self.active_alerts = len(
            self.alerts_data
        )

        self.medicines_due_today = sum(
            1
            for medicine in self.medication_data
            if medicine.get("status") != "Given"
        )

        self.low_stock_items = sum(
            1
            for medicine in self.medication_data
            if medicine.get("stock", 0) <= 5
        )

    # =========================================================
    # REFRESH DASHBOARD
    # =========================================================

    def refresh_dashboard(self):

        self.load_database_data()

        self.cards["Active Alerts"].configure(
            text=str(self.active_alerts)
        )

        self.cards["Residents"].configure(
            text=str(self.resident_count)
        )

        self.cards["Medicines Due Today"].configure(
            text=str(self.medicines_due_today)
        )

        self.cards["Low Stock Items"].configure(
            text=str(self.low_stock_items)
        )

        self.update_sos_banner()

        self.update_recent_events()

        self.update_upcoming_schedule()

    # =========================================================
    # SOS STATUS
    # =========================================================

    def update_sos_banner(self):

        active_sos = get_active_sos_alerts()

        if active_sos:

            count = len(
                active_sos
            )

            if count == 1:

                text = (
                    "🚨  SOS EMERGENCY: "
                    "1 active emergency alert requires attention"
                )

            else:

                text = (
                    f"🚨  SOS EMERGENCY: "
                    f"{count} active emergency alerts require attention"
                )

            self.sos_frame.configure(
                fg_color="#FEF2F2",
                border_color="#FCA5A5"
            )

            self.sos_label.configure(
                text=text,
                text_color="#B91C1C"
            )

        else:

            self.sos_frame.configure(
                fg_color="#ECFDF5",
                border_color="#A7F3D0"
            )

            self.sos_label.configure(
                text="✓  SOS STATUS: No active emergency alerts",
                text_color="#047857"
            )

    # =========================================================
    # AUTOMATIC REFRESH
    # =========================================================

    def start_auto_refresh(self):

        self.auto_refresh_job = self.after(
            60000,
            self.auto_refresh_loop
        )

    def auto_refresh_loop(self):

        self.refresh_dashboard()

        self.auto_refresh_job = self.after(
            60000,
            self.auto_refresh_loop
        )

    # =========================================================
    # RECENT EVENTS
    # =========================================================

    def update_recent_events(self):

        for widget in self.recent_frame.winfo_children():
            widget.destroy()

        # Header
        header = ctk.CTkFrame(
            self.recent_frame,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            padx=18,
            pady=(16, 10)
        )

        ctk.CTkLabel(
            header,
            text="Recent Events",
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            ),
            text_color="#1F2937"
        ).pack(
            side="left"
        )

        ctk.CTkLabel(
            header,
            text="Latest activity",
            font=ctk.CTkFont(
                size=12
            ),
            text_color="#9CA3AF"
        ).pack(
            side="right"
        )

        # Divider
        ctk.CTkFrame(
            self.recent_frame,
            height=1,
            fg_color="#E5E7EB"
        ).pack(
            fill="x",
            padx=18
        )

        if events:

            for event in events[-5:][::-1]:

                event_card = ctk.CTkFrame(
                    self.recent_frame,
                    fg_color="#F9FAFB",
                    corner_radius=8
                )

                event_card.pack(
                    fill="x",
                    padx=18,
                    pady=5
                )

                ctk.CTkLabel(
                    event_card,
                    text="•",
                    font=ctk.CTkFont(
                        size=20,
                        weight="bold"
                    ),
                    text_color="#2563EB"
                ).pack(
                    side="left",
                    padx=(12, 6),
                    pady=8
                )

                ctk.CTkLabel(
                    event_card,
                    text=str(event),
                    font=ctk.CTkFont(
                        size=13
                    ),
                    text_color="#374151",
                    wraplength=430,
                    justify="left"
                ).pack(
                    side="left",
                    anchor="w",
                    padx=(0, 10),
                    pady=9
                )

        else:

            ctk.CTkLabel(
                self.recent_frame,
                text="No recent events",
                font=ctk.CTkFont(
                    size=13
                ),
                text_color="#6B7280"
            ).pack(
                anchor="w",
                padx=18,
                pady=20
            )

    # =========================================================
    # UPCOMING MEDICINE SCHEDULE
    # =========================================================

    def update_upcoming_schedule(self):

        for widget in self.schedule_frame.winfo_children():
            widget.destroy()

        # Header
        header = ctk.CTkFrame(
            self.schedule_frame,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            padx=18,
            pady=(16, 10)
        )

        ctk.CTkLabel(
            header,
            text="Medicine Schedule",
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            ),
            text_color="#1F2937"
        ).pack(
            side="left"
        )

        ctk.CTkLabel(
            header,
            text="Upcoming",
            font=ctk.CTkFont(
                size=12
            ),
            text_color="#9CA3AF"
        ).pack(
            side="right"
        )

        ctk.CTkFrame(
            self.schedule_frame,
            height=1,
            fg_color="#E5E7EB"
        ).pack(
            fill="x",
            padx=18
        )

        upcoming_found = False

        for medicine in self.medication_data:

            if medicine.get("status") == "Given":
                continue

            upcoming_found = True

            medicine_card = ctk.CTkFrame(
                self.schedule_frame,
                fg_color="#F9FAFB",
                corner_radius=8
            )

            medicine_card.pack(
                fill="x",
                padx=18,
                pady=5
            )

            # Time
            ctk.CTkLabel(
                medicine_card,
                text=str(
                    medicine.get(
                        "schedule",
                        "N/A"
                    )
                ),
                font=ctk.CTkFont(
                    size=14,
                    weight="bold"
                ),
                text_color="#2563EB",
                width=90
            ).pack(
                side="left",
                padx=(12, 5),
                pady=10
            )

            details = ctk.CTkFrame(
                medicine_card,
                fg_color="transparent"
            )

            details.pack(
                side="left",
                fill="x",
                expand=True,
                pady=7
            )

            ctk.CTkLabel(
                details,
                text=str(
                    medicine.get(
                        "name",
                        "N/A"
                    )
                ),
                font=ctk.CTkFont(
                    size=13,
                    weight="bold"
                ),
                text_color="#1F2937"
            ).pack(
                anchor="w"
            )

            ctk.CTkLabel(
                details,
                text=(
                    "Resident: "
                    + str(
                        medicine.get(
                            "resident",
                            "N/A"
                        )
                    )
                ),
                font=ctk.CTkFont(
                    size=12
                ),
                text_color="#6B7280"
            ).pack(
                anchor="w",
                pady=(2, 0)
            )

        if not upcoming_found:

            ctk.CTkLabel(
                self.schedule_frame,
                text="✓ No upcoming medicines",
                font=ctk.CTkFont(
                    size=13,
                    weight="bold"
                ),
                text_color="#047857"
            ).pack(
                anchor="w",
                padx=18,
                pady=20
            )

    # =========================================================
    # CREATE SUMMARY CARD
    # =========================================================

    def create_card(
        self,
        parent,
        title,
        value,
        column
    ):

        card = ctk.CTkFrame(
            parent,
            height=115,
            fg_color="#FFFFFF",
            corner_radius=11,
            border_width=1,
            border_color="#E5E7EB"
        )

        card.grid(
            row=0,
            column=column,
            sticky="ew",
            padx=5
        )

        card.grid_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            text_color="#6B7280"
        ).pack(
            anchor="w",
            padx=16,
            pady=(18, 3)
        )

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=ctk.CTkFont(
                size=30,
                weight="bold"
            ),
            text_color="#111827"
        )

        value_label.pack(
            anchor="w",
            padx=16
        )

        return value_label

    # =========================================================
    # NOVA VOICE
    # =========================================================

    def read_dashboard(self):

        active_sos = get_active_sos_alerts()

        if active_sos:

            emergency_message = (
                f"There are {len(active_sos)} "
                f"active SOS emergency alerts. "
            )

        else:

            emergency_message = (
                "There are currently no emergency SOS alerts. "
            )

        message = (
            "NOVA dashboard summary. "
            + emergency_message
            + f"There are {self.active_alerts} active alerts. "
            + f"There are {self.resident_count} residents registered. "
            + f"There are {self.medicines_due_today} medicines due today. "
            + f"There are {self.low_stock_items} low stock items."
        )

        speak(
            message
        )

    # =========================================================
    # LIVE DATE / TIME
    # =========================================================

    def update_time(self):

        current = datetime.now().strftime(
            "%A, %d %B %Y | %I:%M:%S %p"
        )

        self.time_label.configure(
            text=current
        )

        self.time_refresh_job = self.after(
            1000,
            self.update_time
        )

    # =========================================================
    # CLEANUP
    # =========================================================

    def destroy(self):

        if self.auto_refresh_job is not None:

            try:
                self.after_cancel(
                    self.auto_refresh_job
                )
            except Exception:
                pass

            self.auto_refresh_job = None

        if self.time_refresh_job is not None:

            try:
                self.after_cancel(
                    self.time_refresh_job
                )
            except Exception:
                pass

            self.time_refresh_job = None

        super().destroy()
    