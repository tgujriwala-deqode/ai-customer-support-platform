from dataclasses import dataclass
from datetime import datetime , date
from decimal import Decimal


@dataclass
class Ticket:
    ticket_id: str
    customer_id: str
    message: str
    created_at: datetime
    order_id: str | None = None
    category: str | None = None
    status: str = "open"

@dataclass
class Order:
    order_id: str
    customer_id: str
    product_name: str
    category: str
    amount: Decimal
    order_date: date
    delivered_date: date | None = None
    status: str = "placed"


@dataclass
class Policy:
    policy_id: str
    category: str
    max_days: int
    refund_percentage: Decimal
    description: str
    version: str
    valid_from: date
    valid_to: date
    requires_approval: bool = True

@dataclass
class RefundDecision:
    order_id: str
    eligible: bool
    refund_amount: Decimal
    reason: str
    requires_approval: bool = True


@dataclass
class RefundDecision:
    order_id: str
    eligible: bool
    refund_amount: Decimal
    reason: str
    policy_id: str | None = None
    requires_approval: bool = True
