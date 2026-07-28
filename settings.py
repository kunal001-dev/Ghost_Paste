"""
===========================================
 Ghost Paste v1.0
 settings.py
===========================================
"""

import tkinter as tk


class Settings:
    """
    Stores runtime settings and application state.
    """

    def __init__(self):

        # ---------- User Settings ----------

        self.delay = 100
        self.repeat = 1
        self.press_enter = False
        self.enable_countdown = True

        # ---------- Runtime ----------

        self.running = False
        self.worker_thread = None

        # ---------- Mouse ----------

        self.mouse_position = None

        # ---------- GUI Variables ----------

        self.delay_var = None
        self.repeat_var = None
        self.enter_var = None
        self.countdown_var = None
        self.status_var = None
        self.mouse_var = None

    # =====================================================
    # Initialize Tk Variables
    # =====================================================

    def init_gui_variables(self, root):

        self.delay_var = tk.StringVar(root, value=str(self.delay))
        self.repeat_var = tk.StringVar(root, value=str(self.repeat))

        self.enter_var = tk.BooleanVar(
            root,
            value=self.press_enter
        )

        self.countdown_var = tk.BooleanVar(
            root,
            value=self.enable_countdown
        )

        self.status_var = tk.StringVar(
            root,
            value="Ready"
        )

        self.mouse_var = tk.StringVar(
            root,
            value="Mouse : Not Captured"
        )

    # =====================================================
    # Read Values
    # =====================================================

    def get_delay(self):

        try:
            value = int(self.delay_var.get())

            if value < 0:
                return 0

            return value

        except:
            return self.delay

    def get_repeat(self):

        try:
            value = int(self.repeat_var.get())

            if value < 0:
                return 0

            return value

        except:
            return self.repeat

    # =====================================================
    # Update Status
    # =====================================================

    def set_status(self, text):

        if self.status_var:
            self.status_var.set(text)

    def set_mouse_status(self, text):

        if self.mouse_var:
            self.mouse_var.set(text)

    # =====================================================
    # Running State
    # =====================================================

    def start(self):

        self.running = True
        self.set_status("Running...")

    def stop(self):

        self.running = False
        self.set_status("Stopped")


# Global Object

settings = Settings()