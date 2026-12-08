import customtkinter as ctk

from utils.resident_db import (
    add_resident,
    get_residents,
    update_resident,
    delete_resident
)


class Residents(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent, fg_color="#F5F7FA")

        self.residents_data = get_residents()
        self.editing_resident = None
        self.form_mode = None
        self.message_label = None

        # =====================================================
        # HEADER
        # =====================================================

        header_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        header_frame.pack(
            fill="x",
            padx=30,
            pady=(25, 8)
        )

        title_frame = ctk.CTkFrame(
            header_frame,
            fg_color="transparent"
        )
        title_frame.pack(side="left")

        ctk.CTkLabel(
            title_frame,
            text="Residents",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            ),
            text_color="#111827"
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_frame,
            text="Resident records and care information",
            font=ctk.CTkFont(size=13),
            text_color="#6B7280"
        ).pack(
            anchor="w",
            pady=(2, 0)
        )

        # =====================================================
        # ADD RESIDENT BUTTON
        # =====================================================

        add_button_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        add_button_frame.pack(
            fill="x",
            padx=30,
            pady=(2, 8)
        )

        ctk.CTkButton(
            add_button_frame,
            text="+  Add Resident",
            width=145,
            height=40,
            corner_radius=8,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            ),
            command=self.open_add_resident
        ).pack(side="right")

        # =====================================================
        # SEARCH / SUMMARY BAR
        # =====================================================

        toolbar = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=10,
            border_width=1,
            border_color="#E5E7EB"
        )
        toolbar.pack(
            fill="x",
            padx=30,
            pady=(0, 15)
        )

        self.search_entry = ctk.CTkEntry(
            toolbar,
            placeholder_text=(
                "Search by name, room, contact, health or status..."
            ),
            height=40,
            corner_radius=7,
            border_width=1,
            border_color="#D1D5DB",
            font=ctk.CTkFont(size=13)
        )
        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(12, 8),
            pady=12
        )

        self.count_label = ctk.CTkLabel(
            toolbar,
            text="0 residents",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            text_color="#4B5563"
        )
        self.count_label.pack(
            side="right",
            padx=(8, 15)
        )

        self.search_entry.bind(
            "<KeyRelease>",
            self.search_residents
        )

        # =====================================================
        # MAIN CONTENT
        # =====================================================

        self.main_area = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.main_area.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 20)
        )

        # =====================================================
        # LEFT - RESIDENT LIST
        # =====================================================

        self.list_area = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )
        self.list_area.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.list_frame = ctk.CTkScrollableFrame(
            self.list_area,
            fg_color="transparent",
            scrollbar_button_color="#CBD5E1",
            scrollbar_button_hover_color="#94A3B8"
        )
        self.list_frame.pack(
            fill="both",
            expand=True
        )

        # =====================================================
        # RIGHT - INLINE ACTION PANEL
        # =====================================================

        self.action_panel = ctk.CTkFrame(
            self.main_area,
            width=390,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#E5E7EB"
        )
        self.action_panel.pack_propagate(False)

        # Hidden until Add / Edit / Delete is selected.

        self.display_residents(
            self.residents_data
        )

    # =========================================================
    # CLEAR ACTION PANEL
    # =========================================================

    def clear_action_panel(self):

        for widget in self.action_panel.winfo_children():
            widget.destroy()

    # =========================================================
    # REFRESH RESIDENTS
    # =========================================================

    def refresh_residents(self):

        self.residents_data = get_residents()

        self.search_residents()

    # =========================================================
    # DISPLAY RESIDENTS
    # =========================================================

    def display_residents(self, residents):

        for widget in self.list_frame.winfo_children():
            widget.destroy()

        count = len(residents)

        self.count_label.configure(
            text=f"{count} resident" + (
                "s" if count != 1 else ""
            )
        )

        if not residents:

            empty_card = ctk.CTkFrame(
                self.list_frame,
                fg_color="#FFFFFF",
                corner_radius=12,
                border_width=1,
                border_color="#E5E7EB"
            )
            empty_card.pack(
                fill="x",
                padx=5,
                pady=20
            )

            ctk.CTkLabel(
                empty_card,
                text="No residents found",
                font=ctk.CTkFont(
                    size=17,
                    weight="bold"
                ),
                text_color="#374151"
            ).pack(
                pady=(35, 5)
            )

            ctk.CTkLabel(
                empty_card,
                text=(
                    "Try a different search or "
                    "add a new resident."
                ),
                font=ctk.CTkFont(size=13),
                text_color="#6B7280"
            ).pack(
                pady=(0, 35)
            )

            return

        for resident in residents:
            self.create_resident_card(resident)

    # =========================================================
    # CREATE RESIDENT CARD
    # =========================================================

    def create_resident_card(self, resident):

        card = ctk.CTkFrame(
            self.list_frame,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#E2E8F0"
        )
        card.pack(
            fill="x",
            padx=5,
            pady=6
        )

        # -----------------------------------------------------
        # TOP ROW
        # -----------------------------------------------------

        top_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )
        top_frame.pack(
            fill="x",
            padx=20,
            pady=(16, 8)
        )

        name_frame = ctk.CTkFrame(
            top_frame,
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
                resident.get("name", "")
            ),
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            ),
            text_color="#111827"
        ).pack(anchor="w")

        ctk.CTkLabel(
            name_frame,
            text=(
                f"Resident ID  "
                f"#{resident.get('id', '')}"
            ),
            font=ctk.CTkFont(size=11),
            text_color="#9CA3AF"
        ).pack(
            anchor="w",
            pady=(2, 0)
        )

        # -----------------------------------------------------
        # STATUS BADGE
        # -----------------------------------------------------

        status = resident.get(
            "status",
            "Active"
        )

        if status == "Active":
            status_color = "#047857"
            status_background = "#D1FAE5"
        else:
            status_color = "#B91C1C"
            status_background = "#FEE2E2"

        ctk.CTkLabel(
            top_frame,
            text=f"  {status}  ",
            font=ctk.CTkFont(
                size=11,
                weight="bold"
            ),
            text_color=status_color,
            fg_color=status_background,
            corner_radius=6
        ).pack(
            side="right",
            padx=(8, 0)
        )

        # -----------------------------------------------------
        # ROOM BADGE
        # -----------------------------------------------------

        ctk.CTkLabel(
            top_frame,
            text=(
                f"  Room "
                f"{resident.get('room', '')}  "
            ),
            font=ctk.CTkFont(
                size=11,
                weight="bold"
            ),
            text_color="#1D4ED8",
            fg_color="#EFF6FF",
            corner_radius=6
        ).pack(side="right")

        # -----------------------------------------------------
        # DIVIDER
        # -----------------------------------------------------

        ctk.CTkFrame(
            card,
            height=1,
            fg_color="#EEF2F7"
        ).pack(
            fill="x",
            padx=20
        )

        # -----------------------------------------------------
        # INFORMATION GRID
        # -----------------------------------------------------

        info_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )
        info_frame.pack(
            fill="x",
            padx=20,
            pady=(12, 5)
        )

        self.create_info_item(
            info_frame,
            "AGE",
            str(
                resident.get("age", "")
            )
        )

        self.create_info_item(
            info_frame,
            "GENDER",
            str(
                resident.get("gender", "")
            )
        )

        self.create_info_item(
            info_frame,
            "EMERGENCY CONTACT",
            str(
                resident.get("contact", "")
            )
        )

        # -----------------------------------------------------
        # HEALTH INFORMATION
        # -----------------------------------------------------

        health_frame = ctk.CTkFrame(
            card,
            fg_color="#F8FAFC",
            corner_radius=7
        )
        health_frame.pack(
            fill="x",
            padx=20,
            pady=(8, 5)
        )

        ctk.CTkLabel(
            health_frame,
            text="HEALTH INFORMATION",
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color="#64748B"
        ).pack(
            anchor="w",
            padx=12,
            pady=(8, 1)
        )

        ctk.CTkLabel(
            health_frame,
            text=str(
                resident.get(
                    "health",
                    ""
                )
            ),
            font=ctk.CTkFont(size=13),
            text_color="#475569",
            wraplength=850,
            justify="left"
        ).pack(
            anchor="w",
            padx=12,
            pady=(0, 8)
        )

        # -----------------------------------------------------
        # ACTION AREA
        # -----------------------------------------------------

        action_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )
        action_frame.pack(
            fill="x",
            padx=20,
            pady=(7, 14)
        )

        ctk.CTkButton(
            action_frame,
            text="Edit Resident",
            width=120,
            height=32,
            corner_radius=6,
            fg_color="#EFF6FF",
            hover_color="#DBEAFE",
            text_color="#1D4ED8",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            command=lambda r=resident:
                self.open_edit_resident(r)
        ).pack(
            side="right",
            padx=(6, 0)
        )

        ctk.CTkButton(
            action_frame,
            text="Delete",
            width=80,
            height=32,
            corner_radius=6,
            fg_color="#FEF2F2",
            hover_color="#FEE2E2",
            text_color="#B91C1C",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            command=lambda r=resident:
                self.delete_resident_data(r)
        ).pack(side="right")

    # =========================================================
    # INFORMATION ITEM
    # =========================================================

    def create_info_item(
        self,
        parent,
        label,
        value
    ):

        frame = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )
        frame.pack(
            side="left",
            expand=True,
            fill="x"
        )

        ctk.CTkLabel(
            frame,
            text=label,
            font=ctk.CTkFont(
                size=10,
                weight="bold"
            ),
            text_color="#9CA3AF"
        ).pack(anchor="w")

        ctk.CTkLabel(
            frame,
            text=value,
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            ),
            text_color="#374151"
        ).pack(
            anchor="w",
            pady=(2, 0)
        )

    # =========================================================
    # SEARCH RESIDENTS
    # =========================================================

    def search_residents(self, event=None):

        search_text = (
            self.search_entry
            .get()
            .lower()
            .strip()
        )

        if search_text == "":

            self.display_residents(
                self.residents_data
            )

            return

        filtered_residents = []

        for resident in self.residents_data:

            searchable_text = " ".join([
                str(
                    resident.get("name", "")
                ),
                str(
                    resident.get("age", "")
                ),
                str(
                    resident.get("gender", "")
                ),
                str(
                    resident.get("room", "")
                ),
                str(
                    resident.get("contact", "")
                ),
                str(
                    resident.get("health", "")
                ),
                str(
                    resident.get(
                        "status",
                        "Active"
                    )
                )
            ]).lower()

            if search_text in searchable_text:

                filtered_residents.append(
                    resident
                )

        self.display_residents(
            filtered_residents
        )

    # =========================================================
    # OPEN ADD RESIDENT
    # =========================================================

    def open_add_resident(self):

        self.editing_resident = None
        self.form_mode = "add"

        self.open_resident_form(
            mode="add"
        )

    # =========================================================
    # OPEN EDIT RESIDENT
    # =========================================================

    def open_edit_resident(self, resident):

        self.editing_resident = resident
        self.form_mode = "edit"

        self.open_resident_form(
            mode="edit",
            resident=resident
        )

    # =========================================================
    # OPEN INLINE RESIDENT FORM
    # =========================================================

    def open_resident_form(
        self,
        mode="add",
        resident=None
    ):

        self.clear_action_panel()

        self.action_panel.pack(
            side="right",
            fill="y",
            padx=(15, 0)
        )

        if mode == "add":
            title_text = "Add New Resident"
        else:
            title_text = "Edit Resident Details"

        ctk.CTkLabel(
            self.action_panel,
            text=title_text,
            font=ctk.CTkFont(
                size=21,
                weight="bold"
            ),
            text_color="#111827"
        ).pack(
            anchor="w",
            padx=25,
            pady=(25, 3)
        )

        ctk.CTkLabel(
            self.action_panel,
            text=(
                "Enter the resident's care and "
                "contact information."
            ),
            font=ctk.CTkFont(size=12),
            text_color="#6B7280",
            wraplength=320,
            justify="left"
        ).pack(
            anchor="w",
            padx=25,
            pady=(0, 15)
        )

        # -----------------------------------------------------
        # SCROLLABLE FORM
        # -----------------------------------------------------

        form = ctk.CTkScrollableFrame(
            self.action_panel,
            fg_color="transparent"
        )
        form.pack(
            fill="both",
            expand=True,
            padx=10
        )

        self.name_entry = self.create_form_field(
            form,
            "Full Name",
            "Example: Ravi Kumar"
        )

        self.age_entry = self.create_form_field(
            form,
            "Age",
            "Example: 72"
        )

        self.gender_entry = self.create_form_field(
            form,
            "Gender",
            "Example: Male"
        )

        self.room_entry = self.create_form_field(
            form,
            "Room Number",
            "Example: R-105"
        )

        self.contact_entry = self.create_form_field(
            form,
            "Emergency Contact",
            "Example: 9876543210"
        )

        self.health_entry = self.create_form_field(
            form,
            "Health Information",
            "Example: Diabetes, BP"
        )

        # -----------------------------------------------------
        # STATUS
        # -----------------------------------------------------

        ctk.CTkLabel(
            form,
            text="Resident Status",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            text_color="#374151"
        ).pack(
            anchor="w",
            padx=15,
            pady=(5, 4)
        )

        self.status_menu = ctk.CTkOptionMenu(
            form,
            values=[
                "Active",
                "Inactive"
            ],
            height=38,
            corner_radius=7,
            fg_color="#FFFFFF",
            button_color="#2563EB",
            button_hover_color="#1D4ED8",
            text_color="#374151"
        )
        self.status_menu.pack(
            fill="x",
            padx=15,
            pady=(0, 15)
        )

        self.status_menu.set("Active")

        # -----------------------------------------------------
        # FILL EDIT DATA
        # -----------------------------------------------------

        if mode == "edit" and resident:

            self.name_entry.insert(
                0,
                str(
                    resident.get(
                        "name",
                        ""
                    )
                )
            )

            self.age_entry.insert(
                0,
                str(
                    resident.get(
                        "age",
                        ""
                    )
                )
            )

            self.gender_entry.insert(
                0,
                str(
                    resident.get(
                        "gender",
                        ""
                    )
                )
            )

            self.room_entry.insert(
                0,
                str(
                    resident.get(
                        "room",
                        ""
                    )
                )
            )

            self.contact_entry.insert(
                0,
                str(
                    resident.get(
                        "contact",
                        ""
                    )
                )
            )

            self.health_entry.insert(
                0,
                str(
                    resident.get(
                        "health",
                        ""
                    )
                )
            )

            self.status_menu.set(
                resident.get(
                    "status",
                    "Active"
                )
            )

        # -----------------------------------------------------
        # SAVE BUTTON
        # -----------------------------------------------------

        if mode == "add":

            save_text = "Save Resident"
            save_command = self.save_resident

        else:

            save_text = "Update Resident"
            save_command = self.update_resident_data

        ctk.CTkButton(
            self.action_panel,
            text=save_text,
            height=40,
            corner_radius=8,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            ),
            command=save_command
        ).pack(
            fill="x",
            padx=25,
            pady=(8, 6)
        )

        # -----------------------------------------------------
        # CANCEL BUTTON
        # -----------------------------------------------------

        ctk.CTkButton(
            self.action_panel,
            text="Cancel",
            height=36,
            corner_radius=8,
            fg_color="#6B7280",
            hover_color="#4B5563",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            command=self.close_action_panel
        ).pack(
            fill="x",
            padx=25,
            pady=(0, 18)
        )

    # =========================================================
    # CREATE FORM FIELD
    # =========================================================

    def create_form_field(
        self,
        parent,
        label_text,
        placeholder
    ):

        ctk.CTkLabel(
            parent,
            text=label_text,
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            text_color="#374151"
        ).pack(
            anchor="w",
            padx=15,
            pady=(5, 3)
        )

        entry = ctk.CTkEntry(
            parent,
            height=38,
            corner_radius=7,
            border_width=1,
            border_color="#D1D5DB",
            placeholder_text=placeholder,
            font=ctk.CTkFont(size=13)
        )

        entry.pack(
            fill="x",
            padx=15,
            pady=(0, 8)
        )

        return entry

    # =========================================================
    # GET FORM DATA
    # =========================================================

    def get_form_data(self):

        name = self.name_entry.get().strip()
        age = self.age_entry.get().strip()
        gender = self.gender_entry.get().strip()
        room = self.room_entry.get().strip()
        contact = self.contact_entry.get().strip()
        health = self.health_entry.get().strip()
        status = self.status_menu.get()

        if not name:

            self.show_message(
                "Please enter the resident's name.",
                "error"
            )

            return None

        if not age:

            self.show_message(
                "Please enter the resident's age.",
                "error"
            )

            return None

        if not age.isdigit():

            self.show_message(
                "Age must be a number.",
                "error"
            )

            return None

        if not gender:

            self.show_message(
                "Please enter the resident's gender.",
                "error"
            )

            return None

        if not room:

            self.show_message(
                "Please enter the room number.",
                "error"
            )

            return None

        return {
            "name": name,
            "age": age,
            "gender": gender,
            "room": room,
            "contact": (
                contact
                if contact
                else "Not provided"
            ),
            "health": (
                health
                if health
                else "No information"
            ),
            "status": status
        }

    # =========================================================
    # SAVE RESIDENT
    # =========================================================

    def save_resident(self):

        data = self.get_form_data()

        if data is None:
            return

        add_resident(data)

        self.refresh_residents()
        self.close_action_panel()

        self.show_message(
            "✓ Resident added successfully.",
            "success"
        )

    # =========================================================
    # UPDATE RESIDENT
    # =========================================================

    def update_resident_data(self):

        data = self.get_form_data()

        if data is None:
            return

        data["id"] = self.editing_resident["id"]

        update_resident(data)

        self.refresh_residents()

        self.editing_resident = None

        self.close_action_panel()

        self.show_message(
            "✓ Resident updated successfully.",
            "success"
        )

    # =========================================================
    # DELETE RESIDENT
    # =========================================================

    def delete_resident_data(self, resident):

        self.editing_resident = resident
        self.form_mode = "delete"

        self.clear_action_panel()

        self.action_panel.pack(
            side="right",
            fill="y",
            padx=(15, 0)
        )

        ctk.CTkLabel(
            self.action_panel,
            text="Delete Resident",
            font=ctk.CTkFont(
                size=21,
                weight="bold"
            ),
            text_color="#111827"
        ).pack(
            anchor="w",
            padx=25,
            pady=(30, 10)
        )

        ctk.CTkLabel(
            self.action_panel,
            text=(
                "Are you sure you want to delete\n"
                f"{resident.get('name', 'this resident')}?"
            ),
            font=ctk.CTkFont(size=14),
            text_color="#6B7280",
            justify="left"
        ).pack(
            anchor="w",
            padx=25,
            pady=(5, 10)
        )

        warning_frame = ctk.CTkFrame(
            self.action_panel,
            fg_color="#FEF2F2",
            corner_radius=8
        )
        warning_frame.pack(
            fill="x",
            padx=20,
            pady=15
        )

        ctk.CTkLabel(
            warning_frame,
            text="⚠  This action cannot be undone.",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            text_color="#B91C1C"
        ).pack(
            anchor="w",
            padx=15,
            pady=12
        )

        ctk.CTkButton(
            self.action_panel,
            text="Delete Resident",
            height=40,
            corner_radius=8,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            ),
            command=lambda r=resident:
                self.confirm_delete(r)
        ).pack(
            fill="x",
            padx=25,
            pady=(15, 7)
        )

        ctk.CTkButton(
            self.action_panel,
            text="Cancel",
            height=36,
            corner_radius=8,
            fg_color="#6B7280",
            hover_color="#4B5563",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            ),
            command=self.close_action_panel
        ).pack(
            fill="x",
            padx=25
        )

    # =========================================================
    # CONFIRM DELETE
    # =========================================================

    def confirm_delete(self, resident):

        delete_resident(
            resident["id"]
        )

        self.editing_resident = None

        self.refresh_residents()
        self.close_action_panel()

        self.show_message(
            "✓ Resident deleted successfully.",
            "success"
        )

    # =========================================================
    # CLOSE ACTION PANEL
    # =========================================================

    def close_action_panel(self):

        self.form_mode = None
        self.editing_resident = None

        self.clear_action_panel()

        self.action_panel.pack_forget()

    # =========================================================
    # INLINE MESSAGE
    # =========================================================

    def show_message(
        self,
        message,
        message_type="info"
    ):

        colors = {
            "success": "#16A34A",
            "error": "#DC2626",
            "warning": "#D97706",
            "info": "#2563EB"
        }

        if self.message_label is not None:

            try:
                self.message_label.destroy()
            except Exception:
                pass

        self.message_label = ctk.CTkLabel(
            self,
            text=message,
            font=ctk.CTkFont(
                size=13,
                weight="bold"
            ),
            text_color="#FFFFFF",
            fg_color=colors.get(
                message_type,
                "#2563EB"
            ),
            corner_radius=8
        )

        self.message_label.place(
            relx=0.5,
            rely=0.94,
            anchor="center"
        )

        self.after(
            2500,
            self.hide_message
        )

    # =========================================================
    # HIDE MESSAGE
    # =========================================================

    def hide_message(self):

        if self.message_label is not None:

            try:
                self.message_label.destroy()
            except Exception:
                pass

            self.message_label = None