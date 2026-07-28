"""
===========================================
 Ghost Paste v1.0
 mouse_capture.py
===========================================
"""

import pyautogui

from settings import settings


class MouseCapture:
    """
    Handles mouse position capture and clicking.
    """

    def __init__(self):

        self.position = None

    # =====================================
    # Capture Current Mouse Position
    # =====================================

    def capture(self):

        self.position = pyautogui.position()

        settings.mouse_position = self.position

        settings.set_mouse_status(
            f"Mouse : ({self.position.x}, {self.position.y})"
        )

        return self.position

    # =====================================
    # Check If Mouse Exists
    # =====================================

    def is_captured(self):

        return self.position is not None

    # =====================================
    # Perform Click
    # =====================================

    def click(self):

        if not self.is_captured():
            return False

        pyautogui.click(
            self.position.x,
            self.position.y
        )

        return True

    # =====================================
    # Move Only
    # =====================================

    def move(self):

        if not self.is_captured():
            return False

        pyautogui.moveTo(
            self.position.x,
            self.position.y
        )

        return True

    # =====================================
    # Reset
    # =====================================

    def reset(self):

        self.position = None

        settings.mouse_position = None

        settings.set_mouse_status(
            "Mouse : Not Captured"
        )


# ==========================================
# Global Object
# ==========================================

mouse = MouseCapture()