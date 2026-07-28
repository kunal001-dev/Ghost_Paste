"""
===========================================
 Ghost Paste v1.0
 clipboard.py
===========================================
"""

import pyperclip


class ClipboardManager:
    """
    Handles clipboard operations.
    """

    def __init__(self):

        self.last_text = ""

    # =====================================
    # Copy
    # =====================================

    def copy(self, text):

        text = str(text)

        pyperclip.copy(text)

        self.last_text = text

    # =====================================
    # Paste (Read Clipboard)
    # =====================================

    def paste(self):

        try:
            return pyperclip.paste()

        except pyperclip.PyperclipException:
            return ""

    # =====================================
    # Clear Clipboard
    # =====================================

    def clear(self):

        try:
            pyperclip.copy("")
            self.last_text = ""

        except pyperclip.PyperclipException:
            pass

    # =====================================
    # Has Text?
    # =====================================

    def has_text(self):

        return self.paste() != ""

    # =====================================
    # Last Copied
    # =====================================

    def get_last_text(self):

        return self.last_text


# ==========================================
# Global Object
# ==========================================

clipboard = ClipboardManager()