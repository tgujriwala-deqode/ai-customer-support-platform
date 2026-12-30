from datetime import timedelta, datetime

from core.priority import calculate_priority, calculate_sla_deadline


def test_safety_priority():
    result = calculate_priority("safety")

    assert result["priority"] == "critical"
    assert result["response_time"] == timedelta(hours=1)


def test_payment_priority():
    result = calculate_priority("payment")

    assert result["priority"] == "high"
    assert result["response_time"] == timedelta(hours=4)


def test_delivery_priority():
    result = calculate_priority("delivery")

    assert result["priority"] == "medium"
    assert result["response_time"] == timedelta(hours=24)


def test_general_priority():
    result = calculate_priority("general")

    assert result["priority"] == "low"
    assert result["response_time"] == timedelta(hours=48)


def test_unknown_category():
    result = calculate_priority("unknown")

    assert result["priority"] == "low"


def test_case_insensitive_category():
    result = calculate_priority("SAFETY")

    assert result["priority"] == "critical"


def test_safety_sla_deadline():
    created_at = datetime(2026, 12, 29, 10, 0)

    deadline = calculate_sla_deadline("safety", created_at)

    assert deadline == datetime(2026, 12, 29, 11, 0)


def test_delivery_sla_deadline():
    created_at = datetime(2026, 12, 29, 10, 0)

    deadline = calculate_sla_deadline("delivery", created_at)

    assert deadline == datetime(2026, 12, 30, 10, 0)


def test_unknown_category_sla_deadline():
    created_at = datetime(2026, 12, 29, 10, 0)

    deadline = calculate_sla_deadline("unknown", created_at)

    assert deadline == datetime(2026, 12, 31, 10, 0)