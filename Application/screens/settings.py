import customtkinter as ctk

from utils.app_settings import (
    get_settings,
    save_settings
)


class Settings(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(
            parent,
            fg_color="#F5F7FA"
        )

        # =====================================================
        # LOAD SETTINGS
        # =====================================================

        self.settings = get_settings()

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

        title_frame.pack(
            side="left"
        )

        ctk.CTkLabel(
            title_frame,
            text="System Settings",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            ),
            text_color="#111827"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            title_frame,
            text="Configure N.O.V.A. nurse station and system preferences",
            font=ctk.CTkFont(
                size=13
            ),
            text_color="#6B7280"
        ).pack(
            anchor="w",
            pady=(2, 0)
        )

        # =====================================================
        # MAIN SCROLL AREA
        # =====================================================

        settings_frame = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color="#CBD5E1",
            scrollbar_button_hover_color="#94A3B8"
        )

        settings_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(15, 20)
        )

        # =====================================================
        # FACILITY INFORMATION HEADER
        # =====================================================

        self.create_section_header(
            settings_frame,
            "Facility Information",
            "Basic information displayed throughout the nurse station"
        )

        # =====================================================
        # FACILITY INFORMATION CARD
        # =====================================================

        info_card = ctk.CTkFrame(
            settings_frame,
            fg_color="#FFFFFF",
            corner_radius=14,
            border_width=1,
            border_color="#E5E7EB"
        )

        info_card.pack(
            fill="x",
            padx=5,
            pady=(0, 22)
        )

        # =====================================================
        # NURSE STATION NAME
        # =====================================================

        station_frame = ctk.CTkFrame(
            info_card,
            fg_color="transparent"
        )

        station_frame.pack(
            fill="x",
            padx=20,
            pady=(20, 12)
        )

        station_text = ctk.CTkFrame(
            station_frame,
            fg_color="transparent"
        )

        station_text.pack(
            side="left",
            fill="x",
            expand=True
        )

        ctk.CTkLabel(
            station_text,
            text="Nurse Station Name",
            font=ctk.CTkFont(
                size=14,
                weight="bold"
            ),
            text_color="#374151"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            station_text,
            text="Name shown for the central nurse station.",
            font=ctk.CTkFont(
                size=12
            ),
            text_color="#9CA3AF"
        ).pack(
            anchor="w",
            pady=(3, 0)
        )

        self.station_entry = ctk.CTkEntry(
            station_frame,
            width=330,
            height=42,
            corner_radius=8,
            font=ctk.CTkFont(
                size=14
            ),
            border_color="#D1D5DB"
        )

        self.station_entry.pack(
            side="right",
            padx=(20, 0)
        )

        self.station_entry.insert(
            0,
            self.settings["nurse_station_name"]
        )

        # =====================================================
        # DIVIDER
        # =====================================================

        ctk.CTkFrame(
            info_card,
            height=1,
            fg_color="#F1F5F9"
        ).pack(
            fill="x",
            padx=20
        )

        # =====================================================
        # FACILITY NAME
        # =====================================================

        facility_frame = ctk.CTkFrame(
            info_card,
            fg_color="transparent"
        )

        facility_frame.pack(
            fill="x",
            padx=20,
            pady=20
        )

        facility_text = ctk.CTkFrame(
            facility_frame,
            fg_color="transparent"
        )

        facility_text.pack(
            side="left",
            fill="x",
            expand=True
        )

        ctk.CTkLabel(
            facility_text,
            text="Facility Name",
            font=ctk.CTkFont(
                size=14,
                weight="bold"
            ),
            text_color="#374151"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            facility_text,
            text="Name of the care facility using N.O.V.A.",
            font=ctk.CTkFont(
                size=12
            ),
            text_color="#9CA3AF"
        ).pack(
            anchor="w",
            pady=(3, 0)
        )

        self.facility_entry = ctk.CTkEntry(
            facility_frame,
            width=330,
            height=42,
            corner_radius=8,
            font=ctk.CTkFont(
                size=14
            ),
            border_color="#D1D5DB"
        )

        self.facility_entry.pack(
            side="right",
            padx=(20, 0)
        )

        self.facility_entry.insert(
            0,
            self.settings["facility_name"]
        )

        # =====================================================
        # SYSTEM PREFERENCES HEADER
        # =====================================================

        self.create_section_header(
            settings_frame,
            "System Preferences",
            "Control notifications and automatic system refresh behaviour"
        )

        # =====================================================
        # PREFERENCES CARD
        # =====================================================

        preferences_card = ctk.CTkFrame(
            settings_frame,
            fg_color="#FFFFFF",
            corner_radius=14,
            border_width=1,
            border_color="#E5E7EB"
        )

        preferences_card.pack(
            fill="x",
            padx=5,
            pady=(0, 22)
        )

        # =====================================================
        # VOICE ALERTS
        # =====================================================

        voice_frame = ctk.CTkFrame(
            preferences_card,
            fg_color="transparent"
        )

        voice_frame.pack(
            fill="x",
            padx=20,
            pady=20
        )

        voice_text_frame = ctk.CTkFrame(
            voice_frame,
            fg_color="transparent"
        )

        voice_text_frame.pack(
            side="left",
            fill="x",
            expand=True
        )

        ctk.CTkLabel(
            voice_text_frame,
            text="Voice Alerts",
            font=ctk.CTkFont(
                size=14,
                weight="bold"
            ),
            text_color="#374151"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            voice_text_frame,
            text="Enable spoken alerts for important events and notifications.",
            font=ctk.CTkFont(
                size=12
            ),
            text_color="#6B7280"
        ).pack(
            anchor="w",
            pady=(3, 0)
        )

        self.voice_switch = ctk.CTkSwitch(
            voice_frame,
            text="",
            onvalue="ON",
            offvalue="OFF",
            width=50,
            progress_color="#2563EB",
            button_color="#FFFFFF",
            button_hover_color="#F3F4F6"
        )

        self.voice_switch.pack(
            side="right"
        )

        if self.settings["voice_alerts"] == "ON":

            self.voice_switch.select()

        else:

            self.voice_switch.deselect()

        # =====================================================
        # DIVIDER
        # =====================================================

        ctk.CTkFrame(
            preferences_card,
            height=1,
            fg_color="#F1F5F9"
        ).pack(
            fill="x",
            padx=20
        )

        # =====================================================
        # AUTO REFRESH
        # =====================================================

        refresh_frame = ctk.CTkFrame(
            preferences_card,
            fg_color="transparent"
        )

        refresh_frame.pack(
            fill="x",
            padx=20,
            pady=20
        )

        refresh_text_frame = ctk.CTkFrame(
            refresh_frame,
            fg_color="transparent"
        )

        refresh_text_frame.pack(
            side="left",
            fill="x",
            expand=True
        )

        ctk.CTkLabel(
            refresh_text_frame,
            text="Auto Refresh Interval",
            font=ctk.CTkFont(
                size=14,
                weight="bold"
            ),
            text_color="#374151"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            refresh_text_frame,
            text="How often NOVA refreshes system information.",
            font=ctk.CTkFont(
                size=12
            ),
            text_color="#6B7280"
        ).pack(
            anchor="w",
            pady=(3, 0)
        )

        self.refresh_menu = ctk.CTkOptionMenu(
            refresh_frame,
            values=[
                "15 seconds",
                "30 seconds",
                "60 seconds"
            ],
            width=140,
            height=38,
            corner_radius=8,
            fg_color="#2563EB",
            button_color="#2563EB",
            button_hover_color="#1D4ED8",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            )
        )

        self.refresh_menu.pack(
            side="right"
        )

        self.refresh_menu.set(
            f"{self.settings['refresh_interval']} seconds"
        )

        # =====================================================
        # SAVE AREA
        # =====================================================

        save_card = ctk.CTkFrame(
            settings_frame,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#E5E7EB"
        )

        save_card.pack(
            fill="x",
            padx=5,
            pady=(0, 15)
        )

        save_content = ctk.CTkFrame(
            save_card,
            fg_color="transparent"
        )

        save_content.pack(
            fill="x",
            padx=18,
            pady=15
        )

        self.status_label = ctk.CTkLabel(
            save_content,
            text="Changes are saved to the NOVA system database.",
            font=ctk.CTkFont(
                size=12
            ),
            text_color="#6B7280"
        )

        self.status_label.pack(
            side="left"
        )

        ctk.CTkButton(
            save_content,
            text="✓  Save Settings",
            width=155,
            height=40,
            corner_radius=8,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            ),
            command=self.save_settings_data
        ).pack(
            side="right"
        )

    # =========================================================
    # SECTION HEADER
    # =========================================================

    def create_section_header(
        self,
        parent,
        title,
        subtitle
    ):

        frame = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )

        frame.pack(
            fill="x",
            padx=10,
            pady=(5, 10)
        )

        ctk.CTkLabel(
            frame,
            text=title,
            font=ctk.CTkFont(
                size=19,
                weight="bold"
            ),
            text_color="#1F2937"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            frame,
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
    # SAVE SETTINGS
    # =========================================================

    def save_settings_data(self):

        station_name = (
            self.station_entry
            .get()
            .strip()
        )

        facility_name = (
            self.facility_entry
            .get()
            .strip()
        )

        if not station_name:

            station_name = "N.O.V.A. Nurse Station"

        if not facility_name:

            facility_name = "N.O.V.A. Care Facility"

        voice_alerts = self.voice_switch.get()

        refresh_text = self.refresh_menu.get()

        refresh_interval = int(
            refresh_text.split()[0]
        )

        settings = {

            "nurse_station_name":
                station_name,

            "facility_name":
                facility_name,

            "voice_alerts":
                voice_alerts,

            "refresh_interval":
                refresh_interval

        }

        save_settings(
            settings
        )

        self.settings = settings

        self.status_label.configure(
            text="✓  Settings saved successfully.",
            text_color="#047857"
        )

        self.after(
            3000,
            lambda: self.status_label.configure(
                text="Changes are saved to the NOVA system database.",
                text_color="#6B7280"
            )
        )