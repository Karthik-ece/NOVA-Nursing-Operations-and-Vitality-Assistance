import customtkinter as ctk

from utils.medication_db import get_medications


class Inventory(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(
            parent,
            fg_color="#F5F7FA"
        )

        self.medicines = get_medications()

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
            text="Medicine Inventory",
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
            text="Monitor medicine stock, expiry dates and availability",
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
            command=self.refresh_inventory
        ).pack(
            side="right"
        )

        # =====================================================
        # SEARCH AREA
        # =====================================================

        search_frame = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=10,
            border_width=1,
            border_color="#E5E7EB"
        )

        search_frame.pack(
            fill="x",
            padx=30,
            pady=(15, 12)
        )

        ctk.CTkLabel(
            search_frame,
            text="🔍",
            font=ctk.CTkFont(
                size=18
            ),
            text_color="#6B7280"
        ).pack(
            side="left",
            padx=(15, 5)
        )

        self.search_entry = ctk.CTkEntry(
            search_frame,
            placeholder_text="Search medicine, resident, dosage, schedule or expiry...",
            height=42,
            border_width=0,
            fg_color="transparent",
            font=ctk.CTkFont(
                size=14
            )
        )

        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10),
            pady=5
        )

        self.search_entry.bind(
            "<KeyRelease>",
            self.search_inventory
        )

        # =====================================================
        # SUMMARY
        # =====================================================

        self.summary_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.summary_frame.pack(
            fill="x",
            padx=25,
            pady=(0, 15)
        )

        # =====================================================
        # CONTENT
        # =====================================================

        self.content = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color="#CBD5E1",
            scrollbar_button_hover_color="#94A3B8"
        )

        self.content.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 20)
        )

        self.display_inventory(
            self.medicines
        )

    # =========================================================
    # REFRESH
    # =========================================================

    def refresh_inventory(self):

        self.medicines = get_medications()

        self.search_inventory()

    # =========================================================
    # SUMMARY
    # =========================================================

    def update_summary(self):

        for widget in self.summary_frame.winfo_children():
            widget.destroy()

        total_medicines = len(
            self.medicines
        )

        total_stock = sum(
            medicine.get("stock", 0)
            for medicine in self.medicines
        )

        low_stock = sum(
            1
            for medicine in self.medicines
            if 0 < medicine.get("stock", 0) <= 5
        )

        out_of_stock = sum(
            1
            for medicine in self.medicines
            if medicine.get("stock", 0) == 0
        )

        self.create_summary(
            "Medicines",
            total_medicines,
            "#2563EB",
            "Total medicine records"
        )

        self.create_summary(
            "Total Stock",
            total_stock,
            "#059669",
            "Units currently available"
        )

        self.create_summary(
            "Low Stock",
            low_stock,
            "#B45309",
            "5 units or less"
        )

        self.create_summary(
            "Out of Stock",
            out_of_stock,
            "#B91C1C",
            "Immediate attention"
        )

    # =========================================================
    # SUMMARY CARD
    # =========================================================

    def create_summary(
        self,
        title,
        value,
        color,
        subtitle
    ):

        card = ctk.CTkFrame(
            self.summary_frame,
            fg_color="#FFFFFF",
            corner_radius=10,
            border_width=1,
            border_color="#E5E7EB"
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5
        )

        top = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        top.pack(
            fill="x",
            padx=15,
            pady=(12, 0)
        )

        ctk.CTkLabel(
            top,
            text=title,
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            ),
            text_color="#6B7280"
        ).pack(
            side="left"
        )

        ctk.CTkFrame(
            top,
            width=8,
            height=8,
            corner_radius=4,
            fg_color=color
        ).pack(
            side="right"
        )

        ctk.CTkLabel(
            card,
            text=str(value),
            font=ctk.CTkFont(
                size=26,
                weight="bold"
            ),
            text_color=color
        ).pack(
            anchor="w",
            padx=15,
            pady=(3, 0)
        )

        ctk.CTkLabel(
            card,
            text=subtitle,
            font=ctk.CTkFont(
                size=11
            ),
            text_color="#9CA3AF"
        ).pack(
            anchor="w",
            padx=15,
            pady=(0, 12)
        )

    # =========================================================
    # DISPLAY INVENTORY
    # =========================================================

    def display_inventory(
        self,
        medicines
    ):

        for widget in self.content.winfo_children():
            widget.destroy()

        self.update_summary()

        if not medicines:

            empty_card = ctk.CTkFrame(
                self.content,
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

            ctk.CTkLabel(
                empty_card,
                text="No medicines found",
                font=ctk.CTkFont(
                    size=20,
                    weight="bold"
                ),
                text_color="#374151"
            ).pack(
                pady=(30, 5)
            )

            ctk.CTkLabel(
                empty_card,
                text="Try changing your search or add a medicine from Medication.",
                font=ctk.CTkFont(
                    size=13
                ),
                text_color="#6B7280"
            ).pack(
                pady=(0, 30)
            )

            return

        # =====================================================
        # SECTION HEADER
        # =====================================================

        section = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        section.pack(
            fill="x",
            padx=5,
            pady=(5, 8)
        )

        ctk.CTkLabel(
            section,
            text="Current Medicine Stock",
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
            text=f"{len(medicines)} record(s)",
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
        # MEDICINE CARDS
        # =====================================================

        for medicine in medicines:

            self.create_medicine_card(
                medicine
            )

    # =========================================================
    # MEDICINE CARD
    # =========================================================

    def create_medicine_card(
        self,
        medicine
    ):

        stock = medicine.get(
            "stock",
            0
        )

        # =====================================================
        # STOCK COLORS
        # =====================================================

        if stock == 0:

            stock_text = "OUT OF STOCK"
            stock_color = "#B91C1C"
            stock_bg = "#FEE2E2"

        elif stock <= 5:

            stock_text = "LOW STOCK"
            stock_color = "#B45309"
            stock_bg = "#FEF3C7"

        else:

            stock_text = "AVAILABLE"
            stock_color = "#047857"
            stock_bg = "#D1FAE5"

        # =====================================================
        # CARD
        # =====================================================

        card = ctk.CTkFrame(
            self.content,
            fg_color="#FFFFFF",
            corner_radius=14,
            border_width=1,
            border_color="#E5E7EB"
        )

        card.pack(
            fill="x",
            padx=5,
            pady=6
        )

        # =====================================================
        # TOP SECTION
        # =====================================================

        top = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        top.pack(
            fill="x",
            padx=20,
            pady=(15, 5)
        )

        name_frame = ctk.CTkFrame(
            top,
            fg_color="transparent"
        )

        name_frame.pack(
            side="left",
            fill="x",
            expand=True
        )

        ctk.CTkLabel(
            name_frame,
            text=str(
                medicine.get(
                    "name",
                    "Unknown Medicine"
                )
            ),
            font=ctk.CTkFont(
                size=19,
                weight="bold"
            ),
            text_color="#111827"
        ).pack(
            anchor="w"
        )

        ctk.CTkLabel(
            name_frame,
            text=(
                "Resident: "
                + str(
                    medicine.get(
                        "resident",
                        "Unassigned"
                    )
                )
            ),
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            text_color="#6B7280"
        ).pack(
            anchor="w",
            pady=(2, 0)
        )

        # =====================================================
        # STOCK BADGE
        # =====================================================

        ctk.CTkLabel(
            top,
            text=f"  {stock_text}  ",
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color=stock_color,
            fg_color=stock_bg,
            corner_radius=6
        ).pack(
            side="right",
            padx=(10, 0)
        )

        # =====================================================
        # DIVIDER
        # =====================================================

        ctk.CTkFrame(
            card,
            height=1,
            fg_color="#F1F5F9"
        ).pack(
            fill="x",
            padx=20,
            pady=(7, 5)
        )

        # =====================================================
        # DETAILS GRID
        # =====================================================

        details = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        details.pack(
            fill="x",
            padx=20,
            pady=(4, 15)
        )

        self.create_detail(
            details,
            "DOSAGE",
            medicine.get(
                "dosage",
                "-"
            )
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=(0, 50),
            pady=5
        )

        self.create_detail(
            details,
            "SCHEDULE",
            medicine.get(
                "schedule",
                "-"
            )
        ).grid(
            row=0,
            column=1,
            sticky="w",
            padx=(0, 50),
            pady=5
        )

        self.create_detail(
            details,
            "CURRENT STOCK",
            str(stock)
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=(0, 50),
            pady=5
        )

        self.create_detail(
            details,
            "EXPIRY DATE",
            medicine.get(
                "expiry",
                "-"
            )
        ).grid(
            row=1,
            column=1,
            sticky="w",
            padx=(0, 50),
            pady=5
        )

        # =====================================================
        # MEDICATION STATUS
        # =====================================================

        if medicine.get("status") == "Given":

            status_text = "✓  GIVEN TODAY"
            status_color = "#047857"
            status_bg = "#D1FAE5"

        else:

            status_text = "⏳  NOT GIVEN"
            status_color = "#B45309"
            status_bg = "#FEF3C7"

        ctk.CTkLabel(
            details,
            text=f"  {status_text}  ",
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color=status_color,
            fg_color=status_bg,
            corner_radius=6
        ).grid(
            row=0,
            column=2,
            rowspan=2,
            sticky="e",
            padx=(20, 0)
        )

        details.grid_columnconfigure(
            0,
            weight=1
        )

        details.grid_columnconfigure(
            1,
            weight=1
        )

        details.grid_columnconfigure(
            2,
            weight=0
        )

    # =========================================================
    # DETAIL ITEM
    # =========================================================

    def create_detail(
        self,
        parent,
        label,
        value
    ):

        frame = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )

        ctk.CTkLabel(
            frame,
            text=label,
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
                size=13,
                weight="bold"
            ),
            text_color="#374151"
        ).pack(
            anchor="w",
            pady=(2, 0)
        )

        return frame

    # =========================================================
    # SEARCH
    # =========================================================

    def search_inventory(
        self,
        event=None
    ):

        text = (
            self.search_entry
            .get()
            .lower()
            .strip()
        )

        if not text:

            self.display_inventory(
                self.medicines
            )

            return

        results = []

        for medicine in self.medicines:

            searchable = " ".join([
                str(
                    medicine.get(
                        "name",
                        ""
                    )
                ),

                str(
                    medicine.get(
                        "resident",
                        ""
                    )
                ),

                str(
                    medicine.get(
                        "dosage",
                        ""
                    )
                ),

                str(
                    medicine.get(
                        "schedule",
                        ""
                    )
                ),

                str(
                    medicine.get(
                        "expiry",
                        ""
                    )
                )
            ]).lower()

            if text in searchable:

                results.append(
                    medicine
                )

        self.display_inventory(
            results
        )