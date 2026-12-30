"""Small text helpers used as a target for automated changes."""


def slug(text: str) -> str:
    return "-".join(text.lower().split())


def word_count(text: str) -> int:
    return len(text.split())
