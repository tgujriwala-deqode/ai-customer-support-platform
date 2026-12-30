from core.mood_detector import detect_mood


def test_positive_mood():
    assert detect_mood("I am happy with the service") == "positive"


def test_negative_mood():
    assert detect_mood("I am angry and disappointed") == "negative"


def test_neutral_mood():
    assert detect_mood("Where is my order?") == "neutral"


def test_equal_positive_and_negative_words():
    assert detect_mood("Good product but delayed delivery") == "neutral"


def test_case_insensitive_mood():
    assert detect_mood("I am HAPPY") == "positive"