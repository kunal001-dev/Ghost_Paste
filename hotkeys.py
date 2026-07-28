"""
===========================================
 Ghost Paste v1.0
 hotkeys.py
===========================================
"""

import keyboard

from automation import automation
from mouse_capture import mouse
from settings import settings


class HotkeyManager:
    """
    Registers and manages global hotkeys.
    """

    def __init__(self, gui):

        self.gui = gui
        self.registered = False

    # =====================================
    # Register Hotkeys
    # =====================================

    def register(self):

        if self.registered:
            return

        keyboard.add_hotkey(
            "F6",
            self.capture_mouse
        )

        keyboard.add_hotkey(
            "F8",
            self.start
        )

        keyboard.add_hotkey(
            "esc",
            self.stop
        )

        keyboard.add_hotkey(
            "f12",
            self.stop
        )

        keyboard.add_hotkey(
            "pause",
            self.stop
        )

        self.registered = True

    # =====================================
    # Capture Mouse
    # =====================================

    def capture_mouse(self):

        position = mouse.capture()

        settings.set_status(
            f"Mouse Captured ({position.x}, {position.y})"
        )

    # =====================================
    # Start Automation
    # =====================================

    def start(self):

        text = self.gui.get_text()

        automation.start(text)

    # =====================================
    # Stop Automation
    # =====================================

    def stop(self):

        automation.stop()

    # =====================================
    # Remove Hotkeys
    # =====================================

    def unregister(self):

        if not self.registered:
            return

        keyboard.unhook_all_hotkeys()

        self.registered = False


# =====================================
# End of File
# =====================================