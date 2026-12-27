from typing import final

from .object_rule import ObjectRule


@final
class BasicObjectRule(ObjectRule):
    """Holds rules involving default narrators found in character object."""

    def __init__(self):
        narrators = [
            "thinking",
            "thoughts?",
            "narrator",
            "mind",
            "inner voice",
            "inner monologue",
        ]
        # Adds case-insensitivity
        narrator_names = rf"(?i:{'|'.join(narrators)})"
        super().__init__(narrator_names)
