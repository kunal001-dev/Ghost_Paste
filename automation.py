"""
===========================================
 Ghost Paste v1.0
 automation.py
===========================================
"""

import threading
import keyboard
import pyautogui

from settings import settings
from clipboard import clipboard
from mouse_capture import mouse
from countdown import countdown
from utils import sleep_ms, is_text_empty


class Automation:

    def __init__(self):
        pass

    # =====================================
    # Start Automation
    # =====================================

    def start(self, text):

        if settings.running:
            return

        if is_text_empty(text):
            settings.set_status("Textbox is empty")
            return

        if not mouse.is_captured():
            settings.set_status("Capture mouse first (F6)")
            return

        settings.start()

        worker = threading.Thread(
            target=self.worker,
            args=(text,),
            daemon=True
        )

        settings.worker_thread = worker
        worker.start()

    # =====================================
    # Worker Thread
    # =====================================

    def worker(self, text):

        try:

            clipboard.copy(text)

            if not countdown.start():
                return

            repeat = settings.get_repeat()

            if repeat == 0:
                self.run_infinite()
            else:
                self.run_repeat(repeat)

        except Exception as e:

            settings.set_status(
                f"Error : {e}"
            )

        finally:

            settings.stop()

    # =====================================
    # Infinite Mode
    # =====================================

    def run_infinite(self):

        while settings.running:

            if not self.single_cycle():
                break

    # =====================================
    # Repeat Mode
    # =====================================

    def run_repeat(self, repeat):

        for _ in range(repeat):

            if not settings.running:
                break

            if not self.single_cycle():
                break

        if settings.running:
            settings.set_status("Finished")

    # =====================================
    # One Paste Cycle
    # =====================================

    def single_cycle(self):

        if not mouse.click():
            settings.set_status(
                "Mouse not captured"
            )
            return False

        pyautogui.hotkey("ctrl", "v")

        if settings.enter_var.get():
            keyboard.press_and_release("enter")

        sleep_ms(
            settings.get_delay()
        )

        return True

    # =====================================
    # Stop
    # =====================================

    def stop(self):

        settings.stop()


automation = Automation()