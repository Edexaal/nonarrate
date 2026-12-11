from .rule import Rule
import re


class VarSpeakerRule(Rule):
    """Holds rule for variables appearing as speaker names in dialogue statements.

    Sometimes, a developer may create a custom object for assigning a speaker to a
    variable instead of using Character(). For instance:

    define mc = Actor(...)

    Instead of looking for the assignment of a variable, this rule looks at a dialogue
    structure and filter based on the variable name of the speaker. For instance:

    mc "This is a piece of dialogue."

    The rule looks at 'mc' and determine if it needs to be filtered.
    """

    def __init__(self, var_items: str | list[str]):
        if type(var_items) is list:
            var_items = [re.escape(item) for item in var_items]
            var_items = "|".join(var_items)
        super().__init__(rf"^\b(?:{var_items})\b(?!.*=)\s+")
