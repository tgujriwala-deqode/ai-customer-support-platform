import hashlib
import re
from datetime import timedelta

from core.models import Ticket


def clean_message(message: str) -> str:
    """
    Normalize a message before comparing it.
    """
    message = message.lower()
    message = re.sub(r"[^\w\s]", "", message)
    message = re.sub(r"\s+", " ", message)

    return message.strip()


def generate_message_hash(message: str) -> str:
    """
    Generate a SHA-256 hash of the cleaned message.
    """
    cleaned = clean_message(message)

    return hashlib.sha256(cleaned.encode("utf-8")).hexdigest()


def is_exact_duplicate(message1: str, message2: str) -> bool:
    """
    Check whether two messages are identical after cleaning.
    """
    return generate_message_hash(message1) == generate_message_hash(message2)

def calculate_similarity(message1: str, message2: str) -> float:
    """
    Calculate word overlap using Jaccard similarity.
    """
    words1 = set(clean_message(message1).split())
    words2 = set(clean_message(message2).split())

    if not words1 and not words2:
        return 1.0

    if not words1 or not words2:
        return 0.0

    intersection = words1.intersection(words2)
    union = words1.union(words2)

    return len(intersection) / len(union)


def is_similar_duplicate(
    message1: str,
    message2: str,
    threshold: float = 0.6
) -> bool:
    """
    Determine whether two messages are similar enough
    to be considered potential duplicates.
    """
    similarity = calculate_similarity(message1, message2)

    return similarity >= threshold


def is_repeat_ticket(
    current_ticket: Ticket,
    previous_tickets: list[Ticket],
    threshold: float = 0.6
) -> bool:
    """
    Check whether a ticket repeats an earlier complaint
    from the same customer and for the same order
    within the last 48 hours.
    """

    for previous_ticket in previous_tickets:

        # Check customer identity
        if current_ticket.customer_id != previous_ticket.customer_id:
            continue

        # Both tickets must have the same order ID
        if (
            current_ticket.order_id is None
            or current_ticket.order_id != previous_ticket.order_id
        ):
            continue

        # Check whether the previous ticket is within 48 hours
        time_difference = (
            current_ticket.created_at - previous_ticket.created_at
        )

        if not timedelta(0) <= time_difference <= timedelta(hours=48):
            continue

        # Check exact duplicate first
        if is_exact_duplicate(
            current_ticket.message,
            previous_ticket.message
        ):
            return True

        # Check similar messages
        if is_similar_duplicate(
            current_ticket.message,
            previous_ticket.message,
            threshold
        ):
            return True

    return False