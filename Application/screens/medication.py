import customtkinter as ctk
from datetime import datetime

from utils.medication_db import (
    get_medications,
    add_medication,
    update_medication,
    delete_medication
)

from utils.resident_db import get_residents
from utils.voice import speak
from utils.event_db import add_event
from utils.schedule_system import get_schedule_status


class Medication(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent, fg_color="#F5F7FA")

        self.parent = parent
        self.medications = []
        self.refresh_job = None
        self.form_mode = None
        self.editing_medicine = None

        self.load_data()
        self.create_header()
        self.create_toolbar()
        self.create_main_area()

        self.refresh_medications()
        self.start_auto_refresh()

    # =========================================================
    # LOAD DATA
    # =========================================================

    def load_data(self):
        self.medications = get_medications()

    # =========================================================
    # HEADER
    # =========================================================

    def create_header(self):

        header = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        header.pack(
            fill="x",
            padx=30,
            pady=(25, 10)
        )

        title = ctk.CTkLabel(
            header,
            text="Medication Management",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            ),
            text_color="#1F2937"
        )
        title.pack(anchor="w")

        subtitle = ctk.CTkLabel(
            header,
            text="Manage medicines, schedules, dosage and stock",
            font=ctk.CTkFont(size=14),
            text_color="#6B7280"
        )
        subtitle.pack(
            anchor="w",
            pady=(4, 0)
        )

    # =========================================================
    # TOOLBAR
    # =========================================================

    def create_toolbar(self):

        toolbar = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=12
        )
        toolbar.pack(
            fill="x",
            padx=30,
            pady=(5, 15)
        )

        self.search_entry = ctk.CTkEntry(
            toolbar,
            width=350,
            height=40,
            placeholder_text="Search medicine, resident or dosage..."
        )
        self.search_entry.pack(
            side="left",
            padx=15,
            pady=15
        )

        self.search_entry.bind(
            "<KeyRelease>",
            lambda event: self.refresh_medications()
        )

        self.add_button = ctk.CTkButton(
            toolbar,
            text="+  Add Medicine",
            width=150,
            height=40,
            corner_radius=8,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=ctk.CTkFont(
                size=14,
                weight="bold"
            ),
            command=self.open_add_form
        )
        self.add_button.pack(
            side="right",
            padx=15,
            pady=15
        )

    # =========================================================
    # MAIN AREA
    # =========================================================

    def create_main_area(self):

        self.main_area = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.main_area.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(0, 20)
        )

        self.medication_area = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )
        self.medication_area.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.form_area = ctk.CTkFrame(
            self.main_area,
            width=390,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#E5E7EB"
        )

        self.form_area.pack_propagate(False)

    # =========================================================
    # REFRESH MEDICATIONS
    # =========================================================

    def refresh_medications(self):

        self.load_data()

        for widget in self.medication_area.winfo_children():
            widget.destroy()

        search_text = self.search_entry.get().strip().lower()

        filtered = []

        for medicine in self.medications:

            searchable_text = (
                str(medicine.get("name", "")) + " " +
                str(medicine.get("resident", "")) + " " +
                str(medicine.get("dosage", "")) + " " +
                str(medicine.get("schedule", "")) + " " +
                str(medicine.get("expiry", ""))
            ).lower()

            if search_text in searchable_text:
                filtered.append(medicine)

        heading = ctk.CTkLabel(
            self.medication_area,
            text=f"Scheduled Medications   ({len(filtered)})",
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            ),
            text_color="#1F2937"
        )
        heading.pack(
            anchor="w",
            pady=(5, 12)
        )

        list_frame = ctk.CTkScrollableFrame(
            self.medication_area,
            fg_color="transparent"
        )
        list_frame.pack(
            fill="both",
            expand=True
        )

        if not filtered:

            empty = ctk.CTkFrame(
                list_frame,
                fg_color="#FFFFFF",
                corner_radius=12
            )
            empty.pack(
                fill="x",
                pady=10
            )

            empty_label = ctk.CTkLabel(
                empty,
                text="No medications found",
                font=ctk.CTkFont(size=15),
                text_color="#6B7280"
            )
            empty_label.pack(
                pady=30
            )

            return

        for medicine in filtered:
            self.create_medicine_card(
                list_frame,
                medicine
            )

    # =========================================================
    # MEDICINE CARD
    # =========================================================

    def create_medicine_card(self, parent, medicine):

        card = ctk.CTkFrame(
            parent,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#E5E7EB"
        )
        card.pack(
            fill="x",
            pady=7
        )

        top = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )
        top.pack(
            fill="x",
            padx=20,
            pady=(16, 5)
        )

        name = ctk.CTkLabel(
            top,
            text=medicine.get(
                "name",
                "Unknown Medicine"
            ),
            font=ctk.CTkFont(
                size=18,
                weight="bold"
            ),
            text_color="#111827"
        )
        name.pack(
            side="left"
        )

        status = get_schedule_status(medicine)

        status_colors = {
            "Upcoming": "#2563EB",
            "Due Now": "#D97706",
            "Missed": "#DC2626",
            "Given": "#16A34A"
        }

        status_label = ctk.CTkLabel(
            top,
            text=status,
            width=90,
            height=28,
            corner_radius=14,
            fg_color=status_colors.get(
                status,
                "#6B7280"
            ),
            text_color="#FFFFFF",
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            )
        )
        status_label.pack(
            side="right"
        )

        details = ctk.CTkFrame(
            card,
            fg_color="#F9FAFB",
            corner_radius=8
        )
        details.pack(
            fill="x",
            padx=20,
            pady=8
        )

        info_list = [
            "Resident\n" + str(
                medicine.get("resident", "-")
            ),
            "Dosage\n" + str(
                medicine.get("dosage", "-")
            ),
            "Schedule\n" + str(
                medicine.get("schedule", "-")
            ),
            "Stock\n" + str(
                medicine.get("stock", 0)
            ) + " units",
            "Expiry\n" + str(
                medicine.get("expiry", "-")
            )
        ]

        for index, text in enumerate(info_list):

            label = ctk.CTkLabel(
                details,
                text=text,
                justify="left",
                anchor="w",
                font=ctk.CTkFont(size=12),
                text_color="#4B5563"
            )
            label.grid(
                row=0,
                column=index,
                padx=12,
                pady=12,
                sticky="w"
            )

        bottom = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )
        bottom.pack(
            fill="x",
            padx=20,
            pady=(5, 16)
        )

        given_time = medicine.get("given_time")

        if status == "Given" and given_time:

            given_label = ctk.CTkLabel(
                bottom,
                text=f"✓ Given at {given_time}",
                font=ctk.CTkFont(
                    size=12,
                    weight="bold"
                ),
                text_color="#16A34A"
            )
            given_label.pack(
                side="left"
            )

        give_button = ctk.CTkButton(
            bottom,
            text="Give Medicine",
            width=125,
            height=32,
            corner_radius=7,
            fg_color="#16A34A",
            hover_color="#15803D",
            command=lambda m=medicine: self.give_medicine(m)
        )
        give_button.pack(
            side="right",
            padx=(6, 0)
        )

        read_button = ctk.CTkButton(
            bottom,
            text="Read",
            width=70,
            height=32,
            corner_radius=7,
            fg_color="#6B7280",
            hover_color="#4B5563",
            command=lambda m=medicine: self.read_medicine(m)
        )
        read_button.pack(
            side="right",
            padx=(6, 0)
        )

        edit_button = ctk.CTkButton(
            bottom,
            text="Edit",
            width=70,
            height=32,
            corner_radius=7,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=lambda m=medicine: self.open_edit_form(m)
        )
        edit_button.pack(
            side="right",
            padx=(6, 0)
        )

        delete_button = ctk.CTkButton(
            bottom,
            text="Delete",
            width=70,
            height=32,
            corner_radius=7,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            command=lambda m=medicine: self.delete_medicine(m)
        )
        delete_button.pack(
            side="right"
        )

    # =========================================================
    # GIVE MEDICINE
    # =========================================================

    def give_medicine(self, medicine):

        if medicine.get("status") == "Given":

            self.show_message(
                "Medicine has already been given.",
                "warning"
            )
            return

        if medicine.get("stock", 0) <= 0:

            self.show_message(
                "This medicine is out of stock.",
                "error"
            )
            return

        medicine["stock"] -= 1
        medicine["status"] = "Given"
        medicine["given_time"] = datetime.now().strftime(
            "%I:%M %p"
        )
        medicine["given_today"] = True

        update_medication(medicine)

        try:

            add_event(
                f"💊 {medicine['name']} given to "
                f"{medicine['resident']} at "
                f"{medicine['given_time']}"
            )

        except Exception:
            pass

        self.refresh_medications()

        self.show_message(
            f"✓ {medicine['name']} marked as Given.",
            "success"
        )

    # =========================================================
    # READ MEDICINE
    # =========================================================

    def read_medicine(self, medicine):

        message = (
            f"{medicine.get('name', 'Medicine')}. "
            f"For {medicine.get('resident', 'resident')}. "
            f"Dosage {medicine.get('dosage', 'not specified')}. "
            f"Scheduled at "
            f"{medicine.get('schedule', 'not specified')}."
        )

        speak(message)

        self.show_message(
            "Medicine information sent to voice.",
            "info"
        )

    # =========================================================
    # DELETE MEDICINE
    # =========================================================

    def delete_medicine(self, medicine):

        self.clear_form()

        self.form_area.pack(
            side="right",
            fill="y",
            padx=(15, 0)
        )

        for widget in self.form_area.winfo_children():
            widget.destroy()

        title = ctk.CTkLabel(
            self.form_area,
            text="Delete Medicine",
            font=ctk.CTkFont(
                size=21,
                weight="bold"
            ),
            text_color="#111827"
        )
        title.pack(
            anchor="w",
            padx=25,
            pady=(30, 10)
        )

        message = ctk.CTkLabel(
            self.form_area,
            text=(
                f"Are you sure you want to delete\n"
                f"{medicine.get('name', 'this medicine')}?"
            ),
            justify="left",
            font=ctk.CTkFont(size=14),
            text_color="#6B7280"
        )
        message.pack(
            anchor="w",
            padx=25,
            pady=10
        )

        warning = ctk.CTkLabel(
            self.form_area,
            text="This action cannot be undone.",
            font=ctk.CTkFont(size=12),
            text_color="#DC2626"
        )
        warning.pack(
            anchor="w",
            padx=25,
            pady=(5, 25)
        )

        confirm_button = ctk.CTkButton(
            self.form_area,
            text="Delete Medicine",
            height=40,
            corner_radius=8,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            command=lambda: self.confirm_delete(medicine)
        )
        confirm_button.pack(
            fill="x",
            padx=25,
            pady=5
        )

        cancel_button = ctk.CTkButton(
            self.form_area,
            text="Cancel",
            height=40,
            corner_radius=8,
            fg_color="#6B7280",
            hover_color="#4B5563",
            command=self.clear_form
        )
        cancel_button.pack(
            fill="x",
            padx=25,
            pady=5
        )

    def confirm_delete(self, medicine):

        delete_medication(
            medicine["id"]
        )

        self.clear_form()
        self.refresh_medications()

        self.show_message(
            "Medicine deleted successfully.",
            "success"
        )

    # =========================================================
    # ADD FORM
    # =========================================================

    def open_add_form(self):

        self.form_mode = "add"
        self.editing_medicine = None

        self.show_medicine_form()

    # =========================================================
    # EDIT FORM
    # =========================================================

    def open_edit_form(self, medicine):

        self.form_mode = "edit"
        self.editing_medicine = medicine

        self.show_medicine_form()

    # =========================================================
    # INLINE MEDICINE FORM
    # =========================================================

    def show_medicine_form(self):

        self.form_area.pack(
            side="right",
            fill="y",
            padx=(15, 0)
        )

        for widget in self.form_area.winfo_children():
            widget.destroy()

        if self.form_mode == "add":

            title_text = "Add New Medicine"

        else:

            title_text = "Edit Medicine"

        title = ctk.CTkLabel(
            self.form_area,
            text=title_text,
            font=ctk.CTkFont(
                size=21,
                weight="bold"
            ),
            text_color="#111827"
        )
        title.pack(
            anchor="w",
            padx=25,
            pady=(25, 3)
        )

        subtitle = ctk.CTkLabel(
            self.form_area,
            text="Enter medication details below",
            font=ctk.CTkFont(size=12),
            text_color="#6B7280"
        )
        subtitle.pack(
            anchor="w",
            padx=25,
            pady=(0, 18)
        )

        form = ctk.CTkScrollableFrame(
            self.form_area,
            fg_color="transparent"
        )
        form.pack(
            fill="both",
            expand=True,
            padx=10
        )

        # Medicine Name

        ctk.CTkLabel(
            form,
            text="Medicine Name",
            anchor="w",
            font=ctk.CTkFont(size=13)
        ).pack(
            fill="x",
            padx=15,
            pady=(5, 5)
        )

        name_entry = ctk.CTkEntry(
            form,
            height=38,
            placeholder_text="Example: Paracetamol"
        )
        name_entry.pack(
            fill="x",
            padx=15,
            pady=(0, 15)
        )

        # Resident

        ctk.CTkLabel(
            form,
            text="Resident",
            anchor="w",
            font=ctk.CTkFont(size=13)
        ).pack(
            fill="x",
            padx=15,
            pady=(0, 5)
        )

        residents = get_residents()

        resident_names = []

        for resident in residents:

            resident_names.append(
                resident.get("name", "")
            )

        if not resident_names:

            resident_names = [
                "No residents available"
            ]

        resident_menu = ctk.CTkOptionMenu(
            form,
            values=resident_names,
            height=38
        )
        resident_menu.pack(
            fill="x",
            padx=15,
            pady=(0, 15)
        )

        # Dosage

        ctk.CTkLabel(
            form,
            text="Dosage",
            anchor="w",
            font=ctk.CTkFont(size=13)
        ).pack(
            fill="x",
            padx=15,
            pady=(0, 5)
        )

        dosage_entry = ctk.CTkEntry(
            form,
            height=38,
            placeholder_text="Example: 500 mg"
        )
        dosage_entry.pack(
            fill="x",
            padx=15,
            pady=(0, 15)
        )

        # Schedule

        ctk.CTkLabel(
            form,
            text="Schedule",
            anchor="w",
            font=ctk.CTkFont(size=13)
        ).pack(
            fill="x",
            padx=15,
            pady=(0, 5)
        )

        schedule_entry = ctk.CTkEntry(
            form,
            height=38,
            placeholder_text="Example: 10:00 AM"
        )
        schedule_entry.pack(
            fill="x",
            padx=15,
            pady=(0, 15)
        )

        # Stock

        ctk.CTkLabel(
            form,
            text="Stock",
            anchor="w",
            font=ctk.CTkFont(size=13)
        ).pack(
            fill="x",
            padx=15,
            pady=(0, 5)
        )

        stock_entry = ctk.CTkEntry(
            form,
            height=38,
            placeholder_text="Example: 20"
        )
        stock_entry.pack(
            fill="x",
            padx=15,
            pady=(0, 15)
        )

        # Expiry

        ctk.CTkLabel(
            form,
            text="Expiry Date",
            anchor="w",
            font=ctk.CTkFont(size=13)
        ).pack(
            fill="x",
            padx=15,
            pady=(0, 5)
        )

        expiry_entry = ctk.CTkEntry(
            form,
            height=38,
            placeholder_text="Example: 15/09/2026"
        )
        expiry_entry.pack(
            fill="x",
            padx=15,
            pady=(0, 20)
        )

        # Fill existing data

        if self.form_mode == "edit" and self.editing_medicine:

            medicine = self.editing_medicine

            name_entry.insert(
                0,
                medicine.get("name", "")
            )

            if medicine.get("resident", "") in resident_names:

                resident_menu.set(
                    medicine.get("resident", "")
                )

            dosage_entry.insert(
                0,
                medicine.get("dosage", "")
            )

            schedule_entry.insert(
                0,
                medicine.get("schedule", "")
            )

            stock_entry.insert(
                0,
                str(medicine.get("stock", 0))
            )

            expiry_entry.insert(
                0,
                medicine.get("expiry", "")
            )

        # Save function

        def save_medicine():

            name = name_entry.get().strip()
            resident = resident_menu.get().strip()
            dosage = dosage_entry.get().strip()
            schedule = schedule_entry.get().strip()
            stock_text = stock_entry.get().strip()
            expiry = expiry_entry.get().strip()

            if not name:

                self.show_message(
                    "Please enter medicine name.",
                    "error"
                )
                return

            if not dosage:

                self.show_message(
                    "Please enter dosage.",
                    "error"
                )
                return

            if not schedule:

                self.show_message(
                    "Please enter medicine schedule.",
                    "error"
                )
                return

            if not stock_text.isdigit():

                self.show_message(
                    "Stock must be a number.",
                    "error"
                )
                return

            stock = int(stock_text)

            if stock < 0:

                self.show_message(
                    "Stock cannot be negative.",
                    "error"
                )
                return

            if not expiry:

                self.show_message(
                    "Please enter expiry date.",
                    "error"
                )
                return

            if self.form_mode == "add":

                new_medicine = {
                    "name": name,
                    "resident": resident,
                    "dosage": dosage,
                    "schedule": schedule,
                    "stock": stock,
                    "expiry": expiry,
                    "status": "Due",
                    "given_today": False,
                    "given_time": None
                }

                add_medication(
                    new_medicine
                )

                self.clear_form()
                self.refresh_medications()

                self.show_message(
                    "Medicine added successfully.",
                    "success"
                )

            else:

                medicine = self.editing_medicine

                medicine["name"] = name
                medicine["resident"] = resident
                medicine["dosage"] = dosage
                medicine["schedule"] = schedule
                medicine["stock"] = stock
                medicine["expiry"] = expiry

                update_medication(
                    medicine
                )

                self.clear_form()
                self.refresh_medications()

                self.show_message(
                    "Medicine updated successfully.",
                    "success"
                )

        # Buttons

        save_button = ctk.CTkButton(
            self.form_area,
            text="Save Medicine",
            height=40,
            corner_radius=8,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=ctk.CTkFont(
                size=14,
                weight="bold"
            ),
            command=save_medicine
        )
        save_button.pack(
            fill="x",
            padx=25,
            pady=(5, 7)
        )

        cancel_button = ctk.CTkButton(
            self.form_area,
            text="Cancel",
            height=36,
            corner_radius=8,
            fg_color="#6B7280",
            hover_color="#4B5563",
            command=self.clear_form
        )
        cancel_button.pack(
            fill="x",
            padx=25,
            pady=(0, 20)
        )

    # =========================================================
    # CLOSE INLINE FORM
    # =========================================================

    def clear_form(self):

        self.form_mode = None
        self.editing_medicine = None

        for widget in self.form_area.winfo_children():
            widget.destroy()

        self.form_area.pack_forget()

    # =========================================================
    # MESSAGE INSIDE SAME PAGE
    # =========================================================

    def show_message(self, message, message_type="info"):

        colors = {
            "success": "#16A34A",
            "error": "#DC2626",
            "warning": "#D97706",
            "info": "#2563EB"
        }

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

    def hide_message(self):

        if hasattr(self, "message_label"):

            try:
                self.message_label.destroy()
            except Exception:
                pass

            del self.message_label

    # =========================================================
    # AUTO REFRESH
    # =========================================================

    def start_auto_refresh(self):

        self.refresh_job = self.after(
            30000,
            self.auto_refresh
        )

    def auto_refresh(self):

        self.refresh_medications()

        self.refresh_job = self.after(
            30000,
            self.auto_refresh
        )

    # =========================================================
    # CLEANUP
    # =========================================================

    def cleanup(self):

        if self.refresh_job is not None:

            try:
                self.after_cancel(
                    self.refresh_job
                )
            except Exception:
                pass

            self.refresh_job = None