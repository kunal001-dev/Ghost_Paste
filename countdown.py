"""
===========================================
 Ghost Paste v1.0
 countdown.py
===========================================
"""

import time

from settings import settings


class Countdown:
    """
    Handles the countdown before automation starts.
    """

    def __init__(self):

        self.seconds = 3

    # =====================================
    # Start Countdown
    # =====================================

    def start(self):

        if not settings.countdown_var.get():
            return True

        for second in range(self.seconds, 0, -1):

            if not settings.running:
                return False

            settings.set_status(
                f"Starting in {second}..."
            )

            time.sleep(1)

        settings.set_status("Running...")

        return True

    # =====================================
    # Change Countdown Time
    # =====================================

    def set_seconds(self, seconds):

        try:
            seconds = int(seconds)

            if seconds >= 0:
                self.seconds = seconds

        except ValueError:
            pass

    # =====================================
    # Get Countdown Time
    # =====================================

    def get_seconds(self):

        return self.seconds


# ==========================================
# Global Object
# ==========================================

countdown = Countdown()