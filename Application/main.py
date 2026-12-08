import customtkinter as ctk
from datetime import datetime
import traceback

from screens.dashboard import Dashboard
from screens.residents import Residents
from screens.medication import Medication
from screens.alerts import Alerts
from screens.inventory import Inventory
from screens.events import Events
from screens.settings import Settings


# =========================================================
# THEME CONFIGURATION
# =========================================================

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


# =========================================================
# MAIN APPLICATION
# =========================================================

class NOVAApp(ctk.CTk):

    def __init__(self):

        super().__init__()

        # =====================================================
        # WINDOW SETTINGS
        # =====================================================

        self.title(
            "N.O.V.A. - Nursing Operations & Vital Assistance"
        )

        self.geometry("1400x850")

        self.minsize(
            1200,
            700
        )

        # =====================================================
        # MAIN GRID
        # =====================================================

        self.grid_columnconfigure(
            1,
            weight=1
        )

        self.grid_rowconfigure(
            0,
            weight=1
        )

        # =====================================================
        # SIDEBAR
        # =====================================================

        self.sidebar = ctk.CTkFrame(
            self,
            width=240,
            corner_radius=0,
            fg_color="#0F4C81"
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="ns"
        )

        self.sidebar.grid_propagate(False)

        # =====================================================
        # LOGO
        # =====================================================

        self.logo = ctk.CTkLabel(
            self.sidebar,
            text="N.O.V.A.\nNurse Station",
            font=("Arial", 26, "bold"),
            text_color="white"
        )

        self.logo.pack(
            pady=(35, 45)
        )

        # =====================================================
        # SIDEBAR BUTTONS
        # =====================================================

        self.buttons = {}

        menu_items = [
            "Dashboard",
            "Residents",
            "Medication",
            "Alerts",
            "Inventory",
            "Events",
            "Settings"
        ]

        for item in menu_items:

            button = ctk.CTkButton(
                self.sidebar,
                text=item,
                height=45,
                corner_radius=8,
                fg_color="#1769AA",
                hover_color="#1E88E5",
                command=lambda name=item:
                    self.show_screen(name)
            )

            button.pack(
                padx=20,
                pady=8,
                fill="x"
            )

            self.buttons[item] = button

        # =====================================================
        # MAIN CONTAINER
        # =====================================================

        self.main_container = ctk.CTkFrame(
            self,
            fg_color="#F5F7FA",
            corner_radius=0
        )

        self.main_container.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        self.main_container.grid_rowconfigure(
            1,
            weight=1
        )

        self.main_container.grid_columnconfigure(
            0,
            weight=1
        )

        # =====================================================
        # HEADER
        # =====================================================

        self.header = ctk.CTkFrame(
            self.main_container,
            height=80,
            fg_color="white",
            corner_radius=0
        )

        self.header.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=20,
            pady=20
        )

        self.header_title = ctk.CTkLabel(
            self.header,
            text="N.O.V.A. Dashboard",
            font=("Arial", 28, "bold"),
            text_color="#1F2937"
        )

        self.header_title.pack(
            side="left",
            padx=20,
            pady=15
        )

        self.time_label = ctk.CTkLabel(
            self.header,
            text="",
            font=("Arial", 16),
            text_color="#4B5563"
        )

        self.time_label.pack(
            side="right",
            padx=20
        )

        self.update_time()

        # =====================================================
        # SCREEN CONTAINER
        # =====================================================

        self.screen_container = ctk.CTkFrame(
            self.main_container,
            fg_color="#F5F7FA",
            corner_radius=0
        )

        self.screen_container.grid(
            row=1,
            column=0,
            sticky="nsew"
        )

        self.current_screen = None

    # =========================================================
    # UPDATE DATE AND TIME
    # =========================================================

    def update_time(self):

        current_time = datetime.now().strftime(
            "%d %B %Y  |  %I:%M:%S %p"
        )

        self.time_label.configure(
            text=current_time
        )

        self.after(
            1000,
            self.update_time
        )

    # =========================================================
    # SHOW ERROR MESSAGE
    # =========================================================

    def show_error(self, error):

        for widget in self.screen_container.winfo_children():
            widget.destroy()

        error_frame = ctk.CTkFrame(
            self.screen_container,
            fg_color="#FEF2F2",
            corner_radius=12,
            border_width=1,
            border_color="#FCA5A5"
        )

        error_frame.pack(
            fill="both",
            expand=True,
            padx=40,
            pady=40
        )

        ctk.CTkLabel(
            error_frame,
            text="⚠️ Unable to open this section",
            font=ctk.CTkFont(
                size=22,
                weight="bold"
            ),
            text_color="#B91C1C"
        ).pack(
            pady=(60, 15)
        )

        ctk.CTkLabel(
            error_frame,
            text=(
                "An unexpected error occurred.\n"
                "Please try opening the section again."
            ),
            font=ctk.CTkFont(
                size=15
            ),
            text_color="#374151"
        ).pack(
            pady=10
        )

        ctk.CTkButton(
            error_frame,
            text="Back to Dashboard",
            width=170,
            height=40,
            corner_radius=8,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=lambda:
                self.show_screen("Dashboard")
        ).pack(
            pady=25
        )

        print("\n========== N.O.V.A. ERROR ==========")
        traceback.print_exc()
        print("====================================\n")

    # =========================================================
    # SCREEN NAVIGATION
    # =========================================================

    def show_screen(self, screen_name):

        # -----------------------------------------------------
        # Clear previous screen
        # -----------------------------------------------------

        for widget in self.screen_container.winfo_children():
            widget.destroy()

        self.current_screen = None

        # -----------------------------------------------------
        # Update header
        # -----------------------------------------------------

        self.header_title.configure(
            text=f"N.O.V.A. {screen_name}"
        )

        # -----------------------------------------------------
        # Load selected screen safely
        # -----------------------------------------------------

        try:

            if screen_name == "Dashboard":

                self.current_screen = Dashboard(
                    self.screen_container
                )

            elif screen_name == "Residents":

                self.current_screen = Residents(
                    self.screen_container
                )

            elif screen_name == "Medication":

                self.current_screen = Medication(
                    self.screen_container
                )

            elif screen_name == "Alerts":

                self.current_screen = Alerts(
                    self.screen_container
                )

            elif screen_name == "Inventory":

                self.current_screen = Inventory(
                    self.screen_container
                )

            elif screen_name == "Events":

                self.current_screen = Events(
                    self.screen_container
                )

            elif screen_name == "Settings":

                self.current_screen = Settings(
                    self.screen_container
                )

            # -------------------------------------------------
            # Display selected screen
            # -------------------------------------------------

            if self.current_screen is not None:

                self.current_screen.pack(
                    fill="both",
                    expand=True
                )

        except Exception as error:

            self.show_error(
                error
            )


# =========================================================
# START N.O.V.A.
# =========================================================

if __name__ == "__main__":

    app = NOVAApp()

    app.show_screen(
        "Dashboard"
    )

    app.mainloop()