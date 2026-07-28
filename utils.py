"""
===========================================
 Ghost Paste v1.0
 utils.py
===========================================
"""

import time


# ==========================================
# Safe Integer
# ==========================================

def to_int(value, default=0):
    """
    Convert value to integer safely.
    """

    try:
        return int(value)
    except (TypeError, ValueError):
        return default


# ==========================================
# Safe Float
# ==========================================

def to_float(value, default=0.0):
    """
    Convert value to float safely.
    """

    try:
        return float(value)
    except (TypeError, ValueError):
        return default


# ==========================================
# Millisecond Sleep
# ==========================================

def sleep_ms(milliseconds):
    """
    Sleep using milliseconds.
    """

    if milliseconds <= 0:
        return

    time.sleep(milliseconds / 1000)


# ==========================================
# Clamp Value
# ==========================================

def clamp(value, minimum, maximum):
    """
    Restrict a value within a range.
    """

    return max(minimum, min(value, maximum))


# ==========================================
# Repeat Validation
# ==========================================

def normalize_repeat(value):
    """
    0 = Infinite
    Negative values become 0.
    """

    value = to_int(value, 1)

    if value < 0:
        return 0

    return value


# ==========================================
# Delay Validation
# ==========================================

def normalize_delay(value):
    """
    Delay cannot be negative.
    """

    value = to_int(value, 100)

    if value < 0:
        return 0

    return value


# ==========================================
# Empty Text Check
# ==========================================

def is_text_empty(text):
    """
    Returns True if textbox is empty.
    """

    return len(text.strip()) == 0