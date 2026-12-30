# Refund Business Rules

## Policy Version
The policy valid on the order date will be used.

## Refund Eligibility

| Category | Maximum Days | Faulty Refund | Non-Faulty Refund |
|---|---:|---:|---:|
| Electronics | 10 | 100% | 90% |
| Clothing | 30 | 100% | 90% |

## Decision Rules

1. Unknown category: Ask a human.
2. Missing policy: Ask a human.
3. Request before delivery: Ask a human.
4. Request within the eligible period: Allow refund.
5. Request after the eligible period: Reject refund.
6. Faulty product: Full refund.
7. Non-faulty product: 90% refund.
8. Every refund requires human approval.

## Boundary Conditions

- Electronics: Day 10 allowed, day 11 rejected.
- Clothing: Day 30 allowed, day 31 rejected.
- Refund requests before delivery require human review.

## Money Handling

Use Python Decimal for all monetary calculations.
Never use float for financial calculations.