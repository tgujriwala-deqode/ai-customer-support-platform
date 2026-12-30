POSITIVE_WORDS = [
    "happy",
    "good",
    "great",
    "excellent",
    "satisfied",
    "thankful",
    "appreciate",
    "love"
]

NEGATIVE_WORDS = [
    "angry",
    "frustrated",
    "terrible",
    "bad",
    "worst",
    "disappointed",
    "unhappy",
    "hate",
    "delayed",
    "problem"
]



def detect_mood(message: str) -> str:
    """
    Detect whether a customer message has a positive,
    negative, or neutral mood.
    """
    words = message.lower().split()

    positive_count = sum(
        1 for word in words if word.strip(".,!?") in POSITIVE_WORDS
    )

    negative_count = sum(
        1 for word in words if word.strip(".,!?") in NEGATIVE_WORDS
    )

    if negative_count > positive_count:
        return "negative"

    if positive_count > negative_count:
        return "positive"

    return "neutral"