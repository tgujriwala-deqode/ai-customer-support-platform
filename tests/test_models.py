from datetime import datetime,date

from core.models import Ticket, Order, Policy, RefundDecision
from decimal import Decimal


def test_create_ticket():
    ticket = Ticket(
        ticket_id="TKT-001",
        customer_id="CUST-101",
        message="My headphones arrived damaged",
        created_at=datetime(2026, 12, 29, 10, 30),
        order_id="ORD-1001",
        category="electronics"
    )

    assert ticket.ticket_id == "TKT-001"
    assert ticket.customer_id == "CUST-101"
    assert ticket.status == "open"
    assert ticket.order_id == "ORD-1001"


def test_ticket_without_order_id():
    ticket = Ticket(
        ticket_id="TKT-002",
        customer_id="CUST-102",
        message="I need help with my order",
        created_at=datetime(2026, 12, 29, 11, 0)
    )

    assert ticket.order_id is None
    assert ticket.status == "open"


def test_create_order():
    order = Order(
        order_id="ORD-1001",
        customer_id="CUST-101",
        product_name="Wireless Headphones",
        category="electronics",
        amount=Decimal("2500.00"),
        order_date=date(2026, 12, 20),
        delivered_date=date(2026, 12, 24)
    )

    assert order.order_id == "ORD-1001"
    assert order.amount == Decimal("2500.00")
    assert order.category == "electronics"
    assert order.status == "placed"


def test_order_without_delivery_date():
    order = Order(
        order_id="ORD-1002",
        customer_id="CUST-102",
        product_name="T-Shirt",
        category="clothing",
        amount=Decimal("799.00"),
        order_date=date(2026, 12, 28)
    )

    assert order.delivered_date is None

def test_create_policy():
    policy = Policy(
        policy_id="RET-04",
        category="electronics",
        max_days=10,
        refund_percentage=Decimal("100"),
        description="Faulty electronics eligible for full refund",
        version="v1",
        valid_from=date(2026, 1, 1),
        valid_to=date(2026, 12, 31)
    )

    assert policy.policy_id == "RET-04"
    assert policy.category == "electronics"
    assert policy.max_days == 10
    assert policy.refund_percentage == Decimal("100")
    assert policy.requires_approval is True

def test_create_refund_decision():
    decision = RefundDecision(
        order_id="ORD-1001",
        eligible=True,
        refund_amount=Decimal("2500.00"),
        reason="Faulty electronics within the refund period"
    )

    assert decision.order_id == "ORD-1001"
    assert decision.eligible is True
    assert decision.refund_amount == Decimal("2500.00")
    assert decision.requires_approval is True