from datetime import date
from decimal import Decimal

from core.models import Order, Policy, RefundDecision
from core.refund import calculate_refund

def test_electronics_policy_has_100_percent_faulty_refund():
    order = Order(
        order_id="ORD-1001",
        customer_id="CUST-101",
        product_name="Headphones",
        category="electronics",
        amount=Decimal("2500.00"),
        order_date=date(2026, 12, 1),
        delivered_date=date(2026, 12, 5)
    )

    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("100"),
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31),
        description="Faulty electronics",

    )

    # Refund request is made 6 days after delivery.
    requested_date = date(2026, 12, 11)

    assert (requested_date - order.delivered_date).days == 6
    assert policy.refund_percentage == Decimal("100")


def test_electronics_policy_has_10_day_limit():
    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("90"),
        description="Electronics refund policy",
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31) 
)

    assert policy.max_days == 10


def test_electronics_policy_limit_is_not_11_days():
    policy = Policy(
    policy_id="RET-04",
    category="electronics",
    max_days=10,
    refund_percentage=Decimal("90"),
    description="Electronics refund policy",
    version="v1",
    valid_from=date(2026, 1, 1),
    valid_to=date(2026, 12, 31)
)

    assert policy.max_days < 11


def test_clothing_return_period():
    policy = Policy(
        policy_id="RET-01",
        category="clothing",
        max_days=30,
        refund_percentage=Decimal("90"),
        description="Clothing refund policy",
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31)

)

    assert policy.max_days == 30

def test_faulty_electronics_full_refund():
    order = Order(
        order_id="ORD-1001",
        customer_id="CUST-101",
        product_name="Headphones",
        category="electronics",
        amount=Decimal("2500.00"),
        order_date=date(2026, 12, 1),
        delivered_date=date(2026, 12, 5)
    )

    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("100"),
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31),
        description="Faulty electronics",
    )

    decision = calculate_refund(
        order, policy, date(2026, 12, 11), faulty=True
    )

    assert isinstance(decision, RefundDecision)
    assert decision.eligible is True
    assert decision.refund_amount == Decimal("2500.00")
    assert decision.requires_approval is True


def test_electronics_last_eligible_day():
    order = Order(
        order_id="ORD-1002",
        customer_id="CUST-101",
        product_name="Headphones",
        category="electronics",
        amount=Decimal("2500.00"),
        order_date=date(2026, 12, 1),
        delivered_date=date(2026, 12, 1)
    )

    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("100"),
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31),
        description="Faulty electronics"
    )

    decision = calculate_refund(
        order, policy, date(2026, 12, 11), faulty=True
    )

    assert decision.eligible is True

def test_electronics_after_eligible_period():
    order = Order(
        order_id="ORD-1003",
        customer_id="CUST-101",
        product_name="Headphones",
        category="electronics",
        amount=Decimal("2500.00"),
        order_date=date(2026, 12, 1),
        delivered_date=date(2026, 12, 1)
    )

    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("100"),
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31),
        description="Faulty electronics"
    )

    decision = calculate_refund(
        order, policy, date(2026, 12, 12), faulty=True
    )

    assert decision.eligible is False
    assert decision.refund_amount == Decimal("0")
    assert "10" in decision.reason

def test_non_faulty_product_90_percent_refund():
    order = Order(
        order_id="ORD-1004",
        customer_id="CUST-101",
        product_name="Headphones",
        category="electronics",
        amount=Decimal("2500.00"),
        order_date=date(2026, 12, 1),
        delivered_date=date(2026, 12, 5)
    )

    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("90"),
        description="Electronics return policy",
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31)
    )

    decision = calculate_refund(
        order, policy, date(2026, 12, 11), faulty=False
    )

    assert decision.eligible is True
    assert decision.refund_amount == Decimal("2250.00")



def test_missing_refund_policy_requires_human_review():
    order = Order(
        order_id="ORD-1005",
        customer_id="CUST-101",
        product_name="Headphones",
        category="electronics",
        amount=Decimal("2500.00"),
        order_date=date(2026, 12, 1),
        delivered_date=date(2026, 12, 5)
    )

    decision = calculate_refund(
        order, None, date(2026, 12, 11), faulty=True
    )

    assert decision.eligible is False
    assert decision.refund_amount == Decimal("0")
    assert "No refund policy found" in decision.reason
    assert decision.requires_approval is True


def test_undelivered_order_requires_human_review():
    order = Order(
        order_id="ORD-1006",
        customer_id="CUST-101",
        product_name="Headphones",
        category="electronics",
        amount=Decimal("2500.00"),
        order_date=date(2026, 12, 1),
        delivered_date=None
    )

    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("100"),
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31),
        description="Faulty electronics"
    )

    decision = calculate_refund(
        order, policy, date(2026, 12, 11), faulty=True
    )

    assert decision.eligible is False
    assert decision.refund_amount == Decimal("0")
    assert "not been delivered" in decision.reason
    assert decision.requires_approval is True

def test_refund_requested_before_delivery_requires_human_review():
    order = Order(
        order_id="ORD-1007",
        customer_id="CUST-101",
        product_name="Headphones",
        category="electronics",
        amount=Decimal("2500.00"),
        order_date=date(2026, 12, 1),
        delivered_date=date(2026, 12, 10)
    )

    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("100"),
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31),
        description="Faulty electronics"
    )

    decision = calculate_refund(
        order, policy, date(2026, 12, 8), faulty=True
    )

    assert decision.eligible is False
    assert decision.refund_amount == Decimal("0")
    assert "before delivery" in decision.reason
    assert decision.requires_approval is True


def test_policy_category_mismatch_requires_human_review():
    order = Order(
        order_id="ORD-1008",
        customer_id="CUST-101",
        product_name="Headphones",
        category="clothing",
        amount=Decimal("2500.00"),
        order_date=date(2026, 12, 1),
        delivered_date=date(2026, 12, 5)
    )

    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("90"),
        description="Electronics refund policy",
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31)
)

    decision = calculate_refund(
        order, policy, date(2026, 12, 11), faulty=False
    )

    assert decision.eligible is False
    assert decision.refund_amount == Decimal("0")
    assert "category does not match" in decision.reason
    assert decision.requires_approval is True

def test_clothing_last_eligible_day():
    order = Order(
        order_id="ORD-1009",
        customer_id="CUST-102",
        product_name="Jacket",
        category="clothing",
        amount=Decimal("3000.00"),
        order_date=date(2026, 12, 1),
        delivered_date=date(2026, 12, 1)
    )

    policy = Policy(
        policy_id="RET-01",
        category="clothing",
        max_days=30,
        refund_percentage=Decimal("90"),
        description="Clothing refund policy",
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31)
)

    decision = calculate_refund(
        order, policy, date(2026, 12, 31), faulty=False
    )

    assert decision.eligible is True
    assert decision.refund_amount == Decimal("2700.00")
    assert decision.requires_approval is True

def test_clothing_after_eligible_period():
    order = Order(
        order_id="ORD-1010",
        customer_id="CUST-102",
        product_name="Jacket",
        category="clothing",
        amount=Decimal("3000.00"),
        order_date=date(2026, 12, 1),
        delivered_date=date(2026, 12, 1)
    )

    policy = Policy(
        policy_id="RET-01",
        category="clothing",
        max_days=30,
        refund_percentage=Decimal("90"),
        description="Clothing refund policy",
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31)
)

    decision = calculate_refund(
        order, policy, date(2027, 1, 1), faulty=False
    )

    assert decision.eligible is False
    assert decision.refund_amount == Decimal("0")
    assert "31" in decision.reason
    assert decision.requires_approval is True



def test_policy_not_valid_on_order_date():
    order = Order(
        order_id="ORD-1011",
        customer_id="CUST-101",
        product_name="Headphones",
        category="electronics",
        amount=Decimal("2500.00"),
        order_date=date(2025, 12, 31),
        delivered_date=date(2026, 1, 5)
    )

    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("90"),
        description="Electronics refund policy",
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31)
    )

    decision = calculate_refund(
        order, policy, date(2026, 1, 10), faulty=False
    )

    assert decision.eligible is False
    assert decision.refund_amount == Decimal("0")
    assert "not valid" in decision.reason.lower()


def test_policy_valid_on_start_date():
    order = Order(
        order_id="ORD-1012",
        customer_id="CUST-101",
        product_name="Headphones",
        category="electronics",
        amount=Decimal("2500.00"),
        order_date=date(2026, 1, 1),
        delivered_date=date(2026, 1, 5)
    )

    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("90"),
        description="Electronics refund policy",
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31)
    )

    decision = calculate_refund(
        order, policy, date(2026, 1, 10), faulty=False
    )

    assert decision.eligible is True
    assert decision.refund_amount == Decimal("2250.00")

def test_policy_valid_on_end_date():
    order = Order(
        order_id="ORD-1013",
        customer_id="CUST-101",
        product_name="Headphones",
        category="electronics",
        amount=Decimal("2500.00"),
        order_date=date(2026, 12, 31),
        delivered_date=date(2026, 12, 31)
    )

    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("90"),
        description="Electronics refund policy",
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31)
    )

    decision = calculate_refund(
        order, policy, date(2027, 1, 5), faulty=False
    )

    assert decision.eligible is True
    assert decision.refund_amount == Decimal("2250.00")

def test_policy_not_valid_after_end_date():
    order = Order(
        order_id="ORD-1014",
        customer_id="CUST-101",
        product_name="Headphones",
        category="electronics",
        amount=Decimal("2500.00"),
        order_date=date(2027, 1, 1),
        delivered_date=date(2027, 1, 5)
    )

    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("90"),
        description="Electronics refund policy",
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31)
    )

    decision = calculate_refund(
        order, policy, date(2027, 1, 10), faulty=False
    )

    assert decision.eligible is False
    assert decision.refund_amount == Decimal("0")
    assert "not valid" in decision.reason.lower()



def test_faulty_clothing_full_refund():
    order = Order(
        order_id="ORD-1015",
        customer_id="CUST-102",
        product_name="Jacket",
        category="clothing",
        amount=Decimal("3000.00"),
        order_date=date(2026, 12, 1),
        delivered_date=date(2026, 12, 1)
    )

    policy = Policy(
        policy_id="RET-01",
        category="clothing",
        max_days=30,
        refund_percentage=Decimal("90"),
        description="Clothing refund policy",
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31)
    )

    decision = calculate_refund(
        order, policy, date(2026, 12, 10), faulty=True
    )

    assert decision.eligible is True
    assert decision.refund_amount == Decimal("3000.00")
    assert decision.requires_approval is True



def test_successful_refund_decision_contains_reason():
    order = Order(
        order_id="ORD-1016",
        customer_id="CUST-101",
        product_name="Headphones",
        category="electronics",
        amount=Decimal("2500.00"),
        order_date=date(2026, 12, 1),
        delivered_date=date(2026, 12, 1)
    )

    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("90"),
        description="Electronics refund policy",
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31)
    )

    decision = calculate_refund(
        order, policy, date(2026, 12, 5), faulty=False
    )

    assert decision.eligible is True
    assert decision.reason.strip() != ""


def test_successful_refund_contains_policy_id():
    order = Order(
        order_id="ORD-1017",
        customer_id="CUST-101",
        product_name="Headphones",
        category="electronics",
        amount=Decimal("2500.00"),
        order_date=date(2026, 12, 1),
        delivered_date=date(2026, 12, 1)
    )

    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("90"),
        description="Electronics refund policy",
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31)
    )

    decision = calculate_refund(
        order, policy, date(2026, 12, 5), faulty=False
    )

    assert decision.policy_id == "RET-04"


def test_unknown_category_requires_human_review():
    order = Order(
        order_id="ORD-1018",
        customer_id="CUST-103",
        product_name="Office Chair",
        category="furniture",
        amount=Decimal("5000.00"),
        order_date=date(2026, 12, 1),
        delivered_date=date(2026, 12, 1)
    )

    policy = Policy(
        policy_id="RET-99",
        category="furniture",
        max_days=30,
        refund_percentage=Decimal("90"),
        description="Furniture refund policy",
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31)
    )

    decision = calculate_refund(
        order, policy, date(2026, 12, 5), faulty=False
    )

    assert decision.eligible is False
    assert decision.refund_amount == Decimal("0")
    assert decision.requires_approval is True
    assert "human review" in decision.reason.lower()



