import customtkinter as ctk

from utils.event_db import get_events


class Events(ctk.CTkFrame):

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

        title_frame.pack(
            side="left"
        )

        ctk.CTkLabel(
            title_frame,
            text="Event History",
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
            text="Track recent medication, system and nurse station activities",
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
            command=self.refresh_events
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
            pady=(15, 12)
        )

        self.summary_label = ctk.CTkLabel(
            self.summary_frame,
            text="Loading events...",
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

        self.summary_status = ctk.CTkLabel(
            self.summary_frame,
            text="ACTIVITY LOG",
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color="#2563EB",
            fg_color="#EFF6FF",
            corner_radius=6
        )

        self.summary_status.pack(
            side="right",
            padx=16,
            pady=8
        )

        # =====================================================
        # EVENT LIST
        # =====================================================

        self.event_list = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color="#CBD5E1",
            scrollbar_button_hover_color="#94A3B8"
        )

        self.event_list.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 20)
        )

        # =====================================================
        # LOAD EVENTS
        # =====================================================

        self.display_events()

    # =========================================================
    # DISPLAY EVENTS
    # =========================================================

    def display_events(self):

        for widget in self.event_list.winfo_children():
            widget.destroy()

        events = get_events()

        # =====================================================
        # SUMMARY
        # =====================================================

        self.summary_label.configure(
            text=(
                f"{len(events)} recorded event"
                f"{'s' if len(events) != 1 else ''}"
            )
        )

        # =====================================================
        # NO EVENTS
        # =====================================================

        if not events:

            self.create_empty_state()

            return

        # =====================================================
        # SECTION HEADER
        # =====================================================

        section = ctk.CTkFrame(
            self.event_list,
            fg_color="transparent"
        )

        section.pack(
            fill="x",
            padx=5,
            pady=(5, 8)
        )

        ctk.CTkLabel(
            section,
            text="Recent Activity",
            font=ctk.CTkFont(
                size=19,
                weight="bold"
            ),
            text_color="#1F2937"
        ).pack(
            side="left"
        )

        ctk.CTkLabel(
            section,
            text="Latest events first",
            font=ctk.CTkFont(
                size=11,
                weight="bold"
            ),
            text_color="#6B7280",
            fg_color="#E5E7EB",
            corner_radius=5
        ).pack(
            side="right",
            padx=5
        )

        # =====================================================
        # EVENTS
        # =====================================================

        for event in events:

            self.create_event_card(
                event
            )

    # =========================================================
    # EMPTY STATE
    # =========================================================

    def create_empty_state(self):

        empty_card = ctk.CTkFrame(
            self.event_list,
            fg_color="#FFFFFF",
            corner_radius=14,
            border_width=1,
            border_color="#E5E7EB"
        )

        empty_card.pack(
            fill="x",
            padx=5,
            pady=30
        )

        icon_frame = ctk.CTkFrame(
            empty_card,
            width=64,
            height=64,
            corner_radius=32,
            fg_color="#EFF6FF"
        )

        icon_frame.pack(
            pady=(30, 12)
        )

        icon_frame.pack_propagate(False)

        ctk.CTkLabel(
            icon_frame,
            text="✓",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            ),
            text_color="#2563EB"
        ).place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        ctk.CTkLabel(
            empty_card,
            text="No Events Recorded",
            font=ctk.CTkFont(
                size=20,
                weight="bold"
            ),
            text_color="#374151"
        ).pack(
            pady=(0, 4)
        )

        ctk.CTkLabel(
            empty_card,
            text="System activities will appear here as they occur.",
            font=ctk.CTkFont(
                size=13
            ),
            text_color="#6B7280"
        ).pack(
            pady=(0, 30)
        )

    # =========================================================
    # EVENT CARD
    # =========================================================

    def create_event_card(
        self,
        event
    ):

        card = ctk.CTkFrame(
            self.event_list,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#E5E7EB"
        )

        card.pack(
            fill="x",
            padx=5,
            pady=6
        )

        # =====================================================
        # LEFT TIMELINE INDICATOR
        # =====================================================

        timeline = ctk.CTkFrame(
            card,
            width=5,
            corner_radius=3,
            fg_color="#2563EB"
        )

        timeline.pack(
            side="left",
            fill="y",
            padx=(10, 0),
            pady=12
        )

        # =====================================================
        # MAIN CONTENT
        # =====================================================

        content = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        content.pack(
            side="left",
            fill="both",
            expand=True,
            padx=15,
            pady=14
        )

        # =====================================================
        # TOP ROW
        # =====================================================

        top = ctk.CTkFrame(
            content,
            fg_color="transparent"
        )

        top.pack(
            fill="x"
        )

        ctk.CTkLabel(
            top,
            text="SYSTEM EVENT",
            font=ctk.CTkFont(
                size=9,
                weight="bold"
            ),
            text_color="#2563EB",
            fg_color="#EFF6FF",
            corner_radius=5
        ).pack(
            side="left",
            padx=(0, 10)
        )

        ctk.CTkLabel(
            top,
            text=str(
                event.get(
                    "timestamp",
                    ""
                )
            ),
            font=ctk.CTkFont(
                size=11,
                weight="bold"
            ),
            text_color="#6B7280"
        ).pack(
            side="left"
        )

        # =====================================================
        # MESSAGE
        # =====================================================

        ctk.CTkLabel(
            content,
            text=str(
                event.get(
                    "message",
                    ""
                )
            ),
            font=ctk.CTkFont(
                size=14,
                weight="bold"
            ),
            text_color="#374151",
            wraplength=900,
            justify="left"
        ).pack(
            anchor="w",
            pady=(8, 0)
        )

    # =========================================================
    # REFRESH
    # =========================================================

    def refresh_events(self):

        self.display_events()