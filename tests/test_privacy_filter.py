from core.privacy_filter import mask_email, mask_phone, mask_card_number, mask_sensitive_data, mask_address
import json
from pathlib import Path
import re

def test_mask_email():
    text = "Please contact me at customer@gmail.com"

    result = mask_email(text)

    assert result == "Please contact me at [EMAIL]"


def test_mask_multiple_emails():
    text = "Contact a@gmail.com or b@yahoo.com"

    result = mask_email(text)

    assert result == "Contact [EMAIL] or [EMAIL]"


def test_text_without_email():
    text = "My headphones arrived damaged"

    result = mask_email(text)

    assert result == text

def test_mask_phone():
    text = "My phone number is 9876543210"

    result = mask_phone(text)

    assert result == "My phone number is [PHONE]"


def test_mask_phone_with_country_code():
    text = "Call me at +91 9876543210"

    result = mask_phone(text)

    assert result == "Call me at [PHONE]"


def test_mask_phone_with_hyphen():
    text = "My number is +91-9876543210"

    result = mask_phone(text)

    assert result == "My number is [PHONE]"


def test_text_without_phone():
    text = "My headphones arrived damaged"

    result = mask_phone(text)

    assert result == text

def test_mask_card_number():
    text = "My card number is 4111111111111111"

    result = mask_card_number(text)

    assert result == "My card number is [CARD]"


def test_mask_card_number_with_spaces():
    text = "My card number is 4111 1111 1111 1111"

    result = mask_card_number(text)

    assert result == "My card number is [CARD]"


def test_mask_card_number_with_hyphens():
    text = "My card number is 4111-1111-1111-1111"

    result = mask_card_number(text)

    assert result == "My card number is [CARD]"


def test_text_without_card_number():
    text = "My headphones arrived damaged"

    result = mask_card_number(text)

    assert result == text

def test_mask_all_sensitive_data():
    text = (
        "Contact me at customer@gmail.com. "
        "My phone is +91 9876543210. "
        "My card is 4111 1111 1111 1111."
    )

    result = mask_sensitive_data(text)

    assert "[EMAIL]" in result
    assert "[PHONE]" in result
    assert "[CARD]" in result

    assert "customer@gmail.com" not in result
    assert "9876543210" not in result
    assert "4111 1111 1111 1111" not in result


def test_mask_sensitive_data_without_private_information():
    text = "My headphones arrived damaged."

    result = mask_sensitive_data(text)

    assert result == text

def test_mask_flat_address():
    text = "My address is Flat 12, MG Road, Indore"

    result = mask_address(text)

    assert result == "My address is [ADDRESS]"


def test_mask_house_address():
    text = "Deliver to House No. 45, Vijay Nagar, Indore"

    result = mask_address(text)

    assert result == "Deliver to [ADDRESS]"


def test_text_without_address():
    text = "My headphones arrived damaged"

    result = mask_address(text)

    assert result == text


def test_order_ids_are_not_masked():
    order_ids = [f"ORD-{number:04d}" for number in range(1000, 1050)]

    text = " ".join(order_ids)

    result = mask_sensitive_data(text)

    for order_id in order_ids:
        assert order_id in result


def test_mask_50_phone_numbers():
    phone_numbers = [
        f"987654{number:04d}"
        for number in range(50)
    ]

    text = " ".join(phone_numbers)

    result = mask_sensitive_data(text)

    for phone_number in phone_numbers:
        assert phone_number not in result

    assert result.count("[PHONE]") == 50


def test_all_sensitive_data_is_masked():
    text = (
        "My email is customer@gmail.com, "
        "phone is +91 9876543210, "
        "card is 4111 1111 1111 1111, "
        "and address is Flat 12, MG Road, Indore."
    )

    result = mask_sensitive_data(text)

    assert "customer@gmail.com" not in result
    assert "9876543210" not in result
    assert "4111 1111 1111 1111" not in result
    assert "Flat 12" not in result

    assert "[EMAIL]" in result
    assert "[PHONE]" in result
    assert "[CARD]" in result
    assert "[ADDRESS]" in result




def test_sample_ticket_messages_are_privacy_filtered():
    project_root = Path(__file__).resolve().parent.parent
    tickets_file = project_root / "data/tickets/sample_tickets.json"

    with open(tickets_file, encoding="utf-8") as file:
        tickets = json.load(file)

    for ticket in tickets:
        original_message = ticket["message"]
        masked_message = mask_sensitive_data(original_message)

        assert isinstance(masked_message, str)
        assert masked_message.strip() != ""

        # Sensitive information should not remain after masking.
        assert not re.search(
            r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
            masked_message
        )

        assert not re.search(
            r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)",
            masked_message
        )

        assert not re.search(
            r"(?<!\d)(?:\d[ -]?){12,18}\d(?!\d)",
            masked_message
        )




def test_sensitive_data_from_customer_ticket_is_removed():
    ticket_message = (
        "Hello, my order is damaged. "
        "Contact me at rahul@gmail.com or 9876543210. "
        "My card number is 4111 1111 1111 1111. "
        "My address is Flat 12, MG Road, Indore."
    )

    masked_message = mask_sensitive_data(ticket_message)

    sensitive_values = [
        "rahul@gmail.com",
        "9876543210",
        "4111 1111 1111 1111",
        "Flat 12",
    ]

    for value in sensitive_values:
        assert value not in masked_message
