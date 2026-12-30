from core.repeat_detector import (
    clean_message,
    generate_message_hash,
    is_exact_duplicate,
    calculate_similarity,
    is_similar_duplicate,
    is_repeat_ticket
)
from datetime import datetime, timedelta

from core.models import Ticket

def test_clean_message():
    result = clean_message("Hello!!!   WORLD.")

    assert result == "hello world"


def test_same_message_has_same_hash():
    hash1 = generate_message_hash("My order is delayed")
    hash2 = generate_message_hash("My order is delayed")

    assert hash1 == hash2


def test_identical_messages():
    assert is_exact_duplicate(
        "My order is delayed!",
        "MY ORDER IS DELAYED."
    )


def test_different_messages():
    assert not is_exact_duplicate(
        "My order is delayed",
        "My product arrived damaged"
    )


def test_extra_spaces_are_ignored():
    assert is_exact_duplicate(
        "My order is delayed",
        "My   order   is   delayed"
    )

def test_identical_messages_similarity():
    similarity = calculate_similarity(
        "My order is delayed",
        "My order is delayed"
    )

    assert similarity == 1.0


def test_similar_messages_similarity():
    similarity = calculate_similarity(
        "my order is delayed",
        "my order is late"
    )

    assert similarity == 0.6


def test_completely_different_messages():
    similarity = calculate_similarity(
        "my order is delayed",
        "the headphones are damaged"
    )

    assert similarity == 0.0


def test_empty_messages():
    assert calculate_similarity("", "") == 1.0


def test_one_empty_message():
    assert calculate_similarity("my order is delayed", "") == 0.0


def test_similar_messages_are_duplicates():
    assert is_similar_duplicate(
        "my order is delayed",
        "my order is late"
    )


def test_different_messages_are_not_duplicates():
    assert not is_similar_duplicate(
        "my order is delayed",
        "the headphones are damaged"
    )


def test_custom_similarity_threshold():
    assert not is_similar_duplicate(
        "my order is delayed",
        "my order is late",
        threshold=0.8
    )


def test_identical_messages_are_duplicates():
    assert is_similar_duplicate(
        "my order is delayed",
        "my order is delayed"
    )


def test_same_customer_same_order_within_48_hours():
    previous_ticket = Ticket(
        ticket_id="TKT-001",
        customer_id="CUST-101",
        order_id="ORD-1001",
        message="My order has not arrived",
        created_at=datetime(2026, 12, 29, 10, 0)
    )

    current_ticket = Ticket(
        ticket_id="TKT-002",
        customer_id="CUST-101",
        order_id="ORD-1001",
        message="My order has not arrived",
        created_at=datetime(2026, 12, 29, 12, 0)
    )

    result = is_repeat_ticket(
        current_ticket,
        [previous_ticket]
    )

    assert result is True



def test_different_customers_are_not_duplicates():
    previous_ticket = Ticket(
        ticket_id="TKT-003",
        customer_id="CUST-101",
        order_id="ORD-1001",
        message="My order has not arrived",
        created_at=datetime(2026, 12, 29, 10, 0)
    )

    current_ticket = Ticket(
        ticket_id="TKT-004",
        customer_id="CUST-102",
        order_id="ORD-1001",
        message="My order has not arrived",
        created_at=datetime(2026, 12, 29, 12, 0)
    )

    result = is_repeat_ticket(
        current_ticket,
        [previous_ticket]
    )

    assert result is False


def test_different_orders_are_not_duplicates():
    previous_ticket = Ticket(
        ticket_id="TKT-005",
        customer_id="CUST-101",
        order_id="ORD-1001",
        message="My order has not arrived",
        created_at=datetime(2026, 12, 29, 10, 0)
    )

    current_ticket = Ticket(
        ticket_id="TKT-006",
        customer_id="CUST-101",
        order_id="ORD-1002",
        message="My order has not arrived",
        created_at=datetime(2026, 12, 29, 12, 0)
    )

    result = is_repeat_ticket(
        current_ticket,
        [previous_ticket]
    )

    assert result is False

def test_complaint_after_48_hours_is_not_duplicate():
    previous_ticket = Ticket(
        ticket_id="TKT-007",
        customer_id="CUST-101",
        order_id="ORD-1001",
        message="My order has not arrived",
        created_at=datetime(2026, 12, 29, 10, 0)
    )

    current_ticket = Ticket(
        ticket_id="TKT-008",
        customer_id="CUST-101",
        order_id="ORD-1001",
        message="My order has not arrived",
        created_at=datetime(2026, 12, 31, 10, 1)
    )

    result = is_repeat_ticket(
        current_ticket,
        [previous_ticket]
    )

    assert result is False

def test_complaint_exactly_after_48_hours_is_duplicate():
    previous_ticket = Ticket(
        ticket_id="TKT-009",
        customer_id="CUST-101",
        order_id="ORD-1001",
        message="My order has not arrived",
        created_at=datetime(2026, 12, 29, 10, 0)
    )

    current_ticket = Ticket(
        ticket_id="TKT-010",
        customer_id="CUST-101",
        order_id="ORD-1001",
        message="My order has not arrived",
        created_at=datetime(2026, 12, 31, 10, 0)
    )

    result = is_repeat_ticket(
        current_ticket,
        [previous_ticket]
    )

    assert result is True

def test_similar_messages_within_48_hours_are_duplicates():
    previous_ticket = Ticket(
        ticket_id="TKT-011",
        customer_id="CUST-101",
        order_id="ORD-1001",
        message="My order has not arrived",
        created_at=datetime(2026, 12, 29, 10, 0)
    )

    current_ticket = Ticket(
        ticket_id="TKT-012",
        customer_id="CUST-101",
        order_id="ORD-1001",
        message="My order has not arrived yet",
        created_at=datetime(2026, 12, 29, 12, 0)
    )

    result = is_repeat_ticket(
        current_ticket,
        [previous_ticket]
    )

    assert result is True


def test_completely_different_messages_are_not_duplicates():
    previous_ticket = Ticket(
        ticket_id="TKT-013",
        customer_id="CUST-101",
        order_id="ORD-1001",
        message="My order has not arrived",
        created_at=datetime(2026, 12, 29, 10, 0)
    )

    current_ticket = Ticket(
        ticket_id="TKT-014",
        customer_id="CUST-101",
        order_id="ORD-1001",
        message="I want to change my delivery address",
        created_at=datetime(2026, 12, 29, 12, 0)
    )

    result = is_repeat_ticket(
        current_ticket,
        [previous_ticket]
    )

    assert result is False