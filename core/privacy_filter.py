import re


def mask_email(text: str) -> str:
    """
    Replace email addresses with [EMAIL].
    """
    pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"

    return re.sub(pattern, "[EMAIL]", text)

def mask_phone(text: str) -> str:
    """
    Replace Indian phone numbers with [PHONE].
    """
    pattern = r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)"

    return re.sub(pattern, "[PHONE]", text)

def mask_card_number(text: str) -> str:
    """
    Replace 13-19 digit card numbers with [CARD].
    Supports spaces and hyphens between digits.
    """
    pattern = r"(?<!\d)(?:\d[ -]?){12,18}\d(?!\d)"

    return re.sub(pattern, "[CARD]", text)

def mask_sensitive_data(text: str) -> str:
    text = mask_email(text)
    text = mask_phone(text)
    text = mask_card_number(text)
    text = mask_address(text)

    return text

def mask_address(text: str) -> str:
    """
    Mask addresses beginning with common address markers.
    """
    pattern = (
        r"\b(?:Flat|House No\.?|Apartment|Apt)\s*"
        r"[\w/-]+(?:,\s*[^.!?\n]+)?"
    )

    return re.sub(pattern, "[ADDRESS]", text, flags=re.IGNORECASE)