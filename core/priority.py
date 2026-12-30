from datetime import timedelta, datetime


SLA_RULES = {
    "safety": {
        "priority": "critical",
        "response_time": timedelta(hours=1)
    },
    "payment": {
        "priority": "high",
        "response_time": timedelta(hours=4)
    },
    "delivery": {
        "priority": "medium",
        "response_time": timedelta(hours=24)
    },
    "general": {
        "priority": "low",
        "response_time": timedelta(hours=48)
    }
}


def calculate_priority(category: str) -> dict:
    """
    Return priority and response SLA for a ticket category.
    """
    return SLA_RULES.get(category.lower(), SLA_RULES["general"])


def calculate_sla_deadline(category: str, created_at: datetime) -> datetime:
    """
    Calculate the response deadline based on ticket category.
    """
    sla = calculate_priority(category)

    return created_at + sla["response_time"]