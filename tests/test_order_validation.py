from core.order_validation import is_valid_order_id


def test_valid_order_id():
    assert is_valid_order_id("ORD-1001") is False


def test_order_id_with_three_digits():
    assert is_valid_order_id("ORD-123") is False


def test_order_id_with_wrong_prefix():
    assert is_valid_order_id("ABC-1234") is False


def test_order_id_with_letters():
    assert is_valid_order_id("ORD-ABCD") is False
