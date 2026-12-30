
from datetime import date
from decimal import Decimal

from core.models import Order, Policy, RefundDecision


def calculate_refund(
    order: Order,
    policy: Policy | None,
    requested_date: date,
    faulty: bool
) -> RefundDecision:

    # Check whether policy exists
    if policy is None:
        return RefundDecision(
            order_id=order.order_id,
            eligible=False,
            refund_amount=Decimal("0"),
            reason="No refund policy found. Human review required.",
            policy_id=None,
            requires_approval=True
        )

    # Check whether order has been delivered
    if order.delivered_date is None:
        return RefundDecision(
            order_id=order.order_id,
            eligible=False,
            refund_amount=Decimal("0"),
            reason="Order has not been delivered. Human review required.",
            policy_id=policy.policy_id,
            requires_approval=True
        )

    # Check whether refund was requested before delivery
    if requested_date < order.delivered_date:
        return RefundDecision(
            order_id=order.order_id,
            eligible=False,
            refund_amount=Decimal("0"),
            reason="Refund requested before delivery. Human review required.",
            policy_id=policy.policy_id,
            requires_approval=True
        )

    # Check whether order category is supported
    supported_categories = {"electronics", "clothing"}

    if order.category.lower() not in supported_categories:
        return RefundDecision(
            order_id=order.order_id,
            eligible=False,
            refund_amount=Decimal("0"),
            reason="Unknown product category. Human review required.",
            policy_id=policy.policy_id,
            requires_approval=True
        )

    # Check whether policy matches order category
    if policy.category.lower() != order.category.lower():
        return RefundDecision(
            order_id=order.order_id,
            eligible=False,
            refund_amount=Decimal("0"),
            reason="Policy category does not match order category. Human review required.",
            policy_id=policy.policy_id,
            requires_approval=True
        )

    # Check whether policy was valid on the order date
    if not (policy.valid_from <= order.order_date <= policy.valid_to):
        return RefundDecision(
            order_id=order.order_id,
            eligible=False,
            refund_amount=Decimal("0"),
            reason="Policy was not valid on the order date. Human review required.",
            policy_id=policy.policy_id,
            requires_approval=True
        )

    # Calculate days since delivery
    days_since_delivery = (
        requested_date - order.delivered_date
    ).days

    # Check refund eligibility
    if days_since_delivery > policy.max_days:
        return RefundDecision(
            order_id=order.order_id,
            eligible=False,
            refund_amount=Decimal("0"),
            reason=(
                f"Refund rejected: request received {days_since_delivery} "
                f"days after delivery. The maximum allowed period is "
                f"{policy.max_days} days."
            ),
            policy_id=policy.policy_id,
            requires_approval=True
        )

    # Determine refund percentage
    if faulty:
        refund_percentage = Decimal("100")
        refund_reason = "Faulty product qualifies for a full refund."
    else:
        refund_percentage = policy.refund_percentage
        refund_reason = (
            f"Non-faulty product qualifies for a "
            f"{refund_percentage}% refund."
        )

    # Calculate refund amount
    refund_amount = (
        order.amount * refund_percentage / Decimal("100")
    )

    return RefundDecision(
        order_id=order.order_id,
        eligible=True,
        refund_amount=refund_amount,
        reason=refund_reason,
        policy_id=policy.policy_id,
        requires_approval=True
    )
