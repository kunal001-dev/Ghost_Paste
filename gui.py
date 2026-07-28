"""
===========================================
 Ghost Paste v1.0
 gui.py
===========================================
"""

import tkinter as tk
from tkinter import ttk

from settings import settings
from automation import automation
from mouse_capture import mouse
from hotkeys import HotkeyManager


class GhostPasteGUI:

    def __init__(self):

        # ===========================
        # Main Window
        # ===========================

        self.root = tk.Tk()

        self.root.title("Ghost Paste v1.0")

        self.root.geometry("760x650")

        self.root.minsize(760, 650)

        self.root.configure(bg="#202124")

        # ===========================
        # Initialize Tk Variables
        # ===========================

        settings.init_gui_variables(
            self.root
        )

        # ===========================
        # Widgets (Will be created in
        # build_ui())
        # ===========================

        self.main_frame = None

        self.textbox = None

        self.delay_entry = None

        self.repeat_entry = None

        self.enter_check = None

        self.countdown_check = None

        self.capture_btn = None

        self.start_btn = None

        self.stop_btn = None

        self.clear_btn = None

        self.status_label = None

        self.mouse_label = None

        self.hotkey_info = None

        # ===========================
        # Build Complete Interface
        # ===========================

        self.build_ui()

        # ===========================
        # Register Hotkeys
        # ===========================

        self.hotkeys = HotkeyManager(self)

        self.hotkeys.register()

        # ===========================
        # Window Close Event
        # ===========================

        self.root.protocol(

            "WM_DELETE_WINDOW",

            self.close

        )

            # =====================================
    # Build User Interface
    # =====================================

    def build_ui(self):

        # -----------------------------
        # Title
        # -----------------------------

        title = tk.Label(

            self.root,

            text="Ghost Paste",

            font=("Segoe UI", 22, "bold"),

            fg="white",

            bg="#202124"

        )

        title.pack(

            pady=(15, 5)

        )

        # -----------------------------
        # Subtitle
        # -----------------------------

        subtitle = tk.Label(

            self.root,

            text="Fast • Safe • Automatic Clipboard Paster",

            font=("Segoe UI", 10),

            fg="#BDBDBD",

            bg="#202124"

        )

        subtitle.pack(

            pady=(0, 15)

        )

        # -----------------------------
        # Main Container
        # -----------------------------

        self.main_frame = tk.Frame(

            self.root,

            bg="#202124"

        )

        self.main_frame.pack(

            fill="both",

            expand=True,

            padx=15

        )

        # -----------------------------
        # Text Area Frame
        # -----------------------------

        text_frame = tk.Frame(

            self.main_frame,

            bg="#202124"

        )

        text_frame.pack(

            fill="both",

            expand=True

        )

        # -----------------------------
        # Scrollbar
        # -----------------------------

        scrollbar = ttk.Scrollbar(

            text_frame,

            orient="vertical"

        )

        scrollbar.pack(

            side="right",

            fill="y"

        )

        # -----------------------------
        # Textbox
        # -----------------------------

        self.textbox = tk.Text(

            text_frame,

            wrap="word",

            undo=True,

            font=("Consolas", 11),

            height=18,

            padx=10,

            pady=10,

            bg="#2B2B2B",

            fg="white",

            insertbackground="white",

            relief="flat",

            yscrollcommand=scrollbar.set

        )

        self.textbox.pack(

            side="left",

            fill="both",

            expand=True

        )

        scrollbar.config(

            command=self.textbox.yview

        )

        # -----------------------------
        # Default Focus
        # -----------------------------

        self.textbox.focus_set()

                # -----------------------------
        # Settings Frame
        # -----------------------------

        settings_frame = tk.LabelFrame(

            self.main_frame,

            text="Automation Settings",

            font=("Segoe UI", 10, "bold"),

            bg="#202124",

            fg="white",

            padx=15,

            pady=12

        )

        settings_frame.pack(

            fill="x",

            pady=15

        )

        # -----------------------------
        # Delay Label
        # -----------------------------

        tk.Label(

            settings_frame,

            text="Delay (ms)",

            bg="#202124",

            fg="white"

        ).grid(

            row=0,

            column=0,

            sticky="w",

            padx=5,

            pady=5

        )

        # -----------------------------
        # Delay Entry
        # -----------------------------

        self.delay_entry = tk.Entry(

            settings_frame,

            width=10,

            justify="center",

            textvariable=settings.delay_var

        )

        self.delay_entry.grid(

            row=0,

            column=1,

            padx=(5, 20),

            pady=5

        )

        # -----------------------------
        # Repeat Label
        # -----------------------------

        tk.Label(

            settings_frame,

            text="Repeat",

            bg="#202124",

            fg="white"

        ).grid(

            row=0,

            column=2,

            sticky="w",

            padx=5,

            pady=5

        )

        # -----------------------------
        # Repeat Entry
        # -----------------------------

        self.repeat_entry = tk.Entry(

            settings_frame,

            width=10,

            justify="center",

            textvariable=settings.repeat_var

        )

        self.repeat_entry.grid(

            row=0,

            column=3,

            padx=5,

            pady=5

        )

        # -----------------------------
        # Press Enter Checkbox
        # -----------------------------

        self.enter_check = tk.Checkbutton(

            settings_frame,

            text="Press Enter After Paste",

            variable=settings.enter_var,

            bg="#202124",

            fg="white",

            activebackground="#202124",

            activeforeground="white",

            selectcolor="#202124"

        )

        self.enter_check.grid(

            row=1,

            column=0,

            columnspan=2,

            sticky="w",

            pady=(12, 5)

        )

        # -----------------------------
        # Countdown Checkbox
        # -----------------------------

        self.countdown_check = tk.Checkbutton(

            settings_frame,

            text="Enable 3 Second Countdown",

            variable=settings.countdown_var,

            bg="#202124",

            fg="white",

            activebackground="#202124",

            activeforeground="white",

            selectcolor="#202124"

        )

        self.countdown_check.grid(

            row=1,

            column=2,

            columnspan=2,

            sticky="w",

            pady=(12, 5)

        )

                # -----------------------------
        # Button Frame
        # -----------------------------

        button_frame = tk.Frame(

            self.main_frame,

            bg="#202124"

        )

        button_frame.pack(

            fill="x",

            pady=10

        )

        # -----------------------------
        # Capture Mouse Button
        # -----------------------------

        self.capture_btn = tk.Button(

            button_frame,

            text="Capture (F6)",

            width=18,

            font=("Segoe UI", 10, "bold"),

            command=self.capture_mouse

        )

        self.capture_btn.grid(

            row=0,

            column=0,

            padx=5,

            pady=5

        )

        # -----------------------------
        # Start Button
        # -----------------------------

        self.start_btn = tk.Button(

            button_frame,

            text="Start (F8)",

            width=18,

            font=("Segoe UI", 10, "bold"),

            command=self.start

        )

        self.start_btn.grid(

            row=0,

            column=1,

            padx=5,

            pady=5

        )

        # -----------------------------
        # Stop Button
        # -----------------------------

        self.stop_btn = tk.Button(

            button_frame,

            text="Stop",

            width=18,

            font=("Segoe UI", 10, "bold"),

            command=self.stop

        )

        self.stop_btn.grid(

            row=0,

            column=2,

            padx=5,

            pady=5

        )

        # -----------------------------
        # Clear Button
        # -----------------------------

        self.clear_btn = tk.Button(

            button_frame,

            text="Clear",

            width=18,

            font=("Segoe UI", 10, "bold"),

            command=self.clear_text

        )

        self.clear_btn.grid(

            row=0,

            column=3,

            padx=5,

            pady=5

        )

        # -----------------------------
        # Equal Column Width
        # -----------------------------

        for column in range(4):

            button_frame.grid_columnconfigure(

                column,

                weight=1

            )

                    # -----------------------------
        # Status Frame
        # -----------------------------

        status_frame = tk.LabelFrame(

            self.main_frame,

            text="Application Status",

            font=("Segoe UI", 10, "bold"),

            bg="#202124",

            fg="white",

            padx=10,

            pady=10

        )

        status_frame.pack(

            fill="x",

            pady=(5, 10)

        )

        # -----------------------------
        # Mouse Status
        # -----------------------------

        self.mouse_label = tk.Label(

            status_frame,

            textvariable=settings.mouse_var,

            font=("Segoe UI", 10),

            bg="#202124",

            fg="#00E676",

            anchor="w"

        )

        self.mouse_label.pack(

            fill="x",

            pady=(2, 4)

        )

        # -----------------------------
        # Automation Status
        # -----------------------------

        self.status_label = tk.Label(

            status_frame,

            textvariable=settings.status_var,

            font=("Segoe UI", 10, "bold"),

            bg="#202124",

            fg="#FFD54F",

            anchor="w"

        )

        self.status_label.pack(

            fill="x"

        )

        # -----------------------------
        # Separator
        # -----------------------------

        ttk.Separator(

            self.main_frame,

            orient="horizontal"

        ).pack(

            fill="x",

            pady=(5, 10)

        )

        # -----------------------------
        # Hotkey Information
        # -----------------------------

        self.hotkey_info = tk.Label(

            self.main_frame,

            text=(

                "Hotkeys :   "

                "F6 = Capture Mouse   |   "

                "F8 = Start   |   "

                "ESC / F12 / Pause = Stop"

            ),

            font=("Segoe UI", 9),

            bg="#202124",

            fg="#BDBDBD"

        )

        self.hotkey_info.pack(

            pady=(0, 10)

        )

            # =====================================
    # Get Text From Textbox
    # =====================================

    def get_text(self):

        return self.textbox.get(

            "1.0",

            "end-1c"

        )

    # =====================================
    # Clear Textbox
    # =====================================

    def clear_text(self):

        self.textbox.delete(

            "1.0",

            tk.END

        )

        self.textbox.focus_set()

        settings.set_status(

            "Textbox Cleared"

        )

    # =====================================
    # Capture Mouse Position
    # =====================================

    def capture_mouse(self):

        position = mouse.capture()

        if position:

            settings.set_status(

                f"Mouse Captured ({position.x}, {position.y})"

            )

        else:

            settings.set_status(

                "Mouse Capture Failed"

            )

    # =====================================
    # Set Status
    # =====================================

    def set_status(

        self,

        text

    ):

        settings.set_status(

            text

        )

    # =====================================
    # Focus Textbox
    # =====================================

    def focus_textbox(self):

        self.textbox.focus_set()

    # =====================================
    # Enable Controls
    # =====================================

    def enable_controls(self):

        self.delay_entry.config(

            state="normal"

        )

        self.repeat_entry.config(

            state="normal"

        )

        self.enter_check.config(

            state="normal"

        )

        self.countdown_check.config(

            state="normal"

        )

        self.capture_btn.config(

            state="normal"

        )

        self.start_btn.config(

            state="normal"

        )

    # =====================================
    # Disable Controls
    # =====================================

    def disable_controls(self):

        self.delay_entry.config(

            state="disabled"

        )

        self.repeat_entry.config(

            state="disabled"

        )

        self.enter_check.config(

            state="disabled"

        )

        self.countdown_check.config(

            state="disabled"

        )

        self.capture_btn.config(

            state="disabled"

        )

        self.start_btn.config(

            state="disabled"

        )

            # =====================================
    # Start Automation
    # =====================================

    def start(self):

        if settings.running:

            return

        self.disable_controls()

        automation.start(

            self.get_text()

        )

    # =====================================
    # Stop Automation
    # =====================================

    def stop(self):

        automation.stop()

        self.enable_controls()

        self.focus_textbox()

    # =====================================
    # Automation Finished
    # =====================================

    def automation_finished(self):

        self.enable_controls()

        self.focus_textbox()

    # =====================================
    # Reset UI
    # =====================================

    def reset_ui(self):

        self.enable_controls()

        settings.set_status(

            "Ready"

        )

    # =====================================
    # Check Running State
    # =====================================

    def is_running(self):

        return settings.running

    # =====================================
    # Refresh Window
    # =====================================

    def refresh(self):

        self.root.update_idletasks()

            # =====================================
    # Close Application
    # =====================================

    def close(self):

        try:

            automation.stop()

        except Exception:

            pass

        try:

            self.hotkeys.unregister()

        except Exception:

            pass

        self.root.destroy()

    # =====================================
    # Run Application
    # =====================================

    def run(self):

        self.focus_textbox()

        self.root.mainloop()


# ==========================================
# End of File
# ==========================================