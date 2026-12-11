import re
from argparse import Namespace
from typing import final
from lib.validator import ObjectStrategy, IValidatorChain, IValidatorChainSolo, NullStrategy
from lib.file.filter import InvalidRenpyFilter, ValidRenpyFilter
from lib.custom_types import FilterTag
from lib.validator.rule import SpeakerRules, DialogueRules, QuoteRules, Rule, BuiltInSpeakerRules
from lib.validator.rule.dialogue_rule import DialogueRule


@final
class ArgAssembler:
    """Provides a class for converting parsed arguments into something more useful."""

    __narg_validators: dict[str, type[IValidatorChain]] = {
        FilterTag.TEXT_TAGS.value: IValidatorChainSolo,
        FilterTag.QUOTED_CHARS.value: IValidatorChainSolo,
        FilterTag.RENPY_VARS.value: ObjectStrategy,
        FilterTag.OBJ_CHARS.value: ObjectStrategy,
        FilterTag.PYTHON_VARS.value: ObjectStrategy,
        FilterTag.PARENTHETICALS.value: IValidatorChainSolo,
        FilterTag.SPEAKER_VARS.value: IValidatorChainSolo,
    }
    __quote_validators: list[IValidatorChain] = [
        IValidatorChainSolo(QuoteRules.EXPRESSION_CUE_TILDA.value),
        IValidatorChainSolo(QuoteRules.EXPRESSION_CUE_ASTERISK.value),
        IValidatorChainSolo(QuoteRules.ITALIC.value),
        IValidatorChainSolo(QuoteRules.ONLY_PUNCTUATION.value),
        IValidatorChainSolo(QuoteRules.PARENTHESIS.value),
        IValidatorChainSolo(QuoteRules.GUILLEMET_SINGLE.value),
        IValidatorChainSolo(QuoteRules.GUILLEMET_DOUBLE.value),
    ]

    @classmethod
    def assemble(cls, args: Namespace):
        """Convert parsed arguments to useful types.

        Args:
            args: Namespace class containing parsed arguments.
        """
        args.img_attrs = "|".join(args.img_attrs) if args.img_attrs else None
        cls.__line_filters(args)
        cls.__quote_filters(args)
        cls.__file_filters(args)

    @classmethod
    def __line_filters(cls, args: Namespace):
        """Convert parsed argument for filters in validators.

        At the end, the results are placed in the arg.validator attribute.

        Args:
            args: Namespace class containing parsed arguments.
        """
        args.validator = NullStrategy()
        current_validator = args.validator
        if args.narr_types:
            for narr_type in args.narr_types:
                narr_filters = cls.__get_filters(narr_type, args.img_attrs)
                if type(narr_filters) is list:
                    for validator in narr_filters:
                        current_validator.next_validator = validator
                        current_validator = current_validator.next_validator
                else:
                    current_validator.next_validator = narr_filters
                    current_validator = current_validator.next_validator
        current_validator = cls.__narg_filter(
            current_validator,
            cls.__escape(args, args.text_tags),
            FilterTag.TEXT_TAGS.value,
            DialogueRules.TEXT_TAG.value,
        )
        current_validator = cls.__narg_filter(
            current_validator,
            cls.__escape(args, args.quoted_chars),
            FilterTag.QUOTED_CHARS.value,
            SpeakerRules.CHARACTER.value,
        )
        current_validator = cls.__narg_filter(
            current_validator, cls.__escape(args, args.obj_chars), FilterTag.OBJ_CHARS.value, SpeakerRules.OBJECT.value
        )
        current_validator = cls.__narg_filter(
            current_validator,
            cls.__escape(args, args.renpy_vars),
            FilterTag.RENPY_VARS.value,
            SpeakerRules.OBJECT_VAR.value,
        )
        current_validator = cls.__narg_filter(
            current_validator,
            cls.__escape(args, args.python_vars),
            FilterTag.PYTHON_VARS.value,
            SpeakerRules.PYTHON_VAR.value,
        )
        current_validator = cls.__narg_filter(
            current_validator,
            cls.__escape(args, args.parentheticals),
            FilterTag.PARENTHETICALS.value,
            DialogueRules.PARENTHETICAL.value,
            args.img_attrs,
        )
        current_validator = cls.__narg_filter(
            current_validator,
            cls.__escape(args, args.speaker_vars),
            FilterTag.SPEAKER_VARS.value,
            SpeakerRules.SPEAKER_VAR.value,
        )

    @staticmethod
    def __dialogue_filter(rule: DialogueRule, img_attrs: str | None) -> IValidatorChainSolo:
        new_rule = rule
        if img_attrs:
            new_rule = rule.with_img_attr(img_attrs)
        return IValidatorChainSolo(new_rule)

    @classmethod
    def __get_filters(cls, option_name: str, img_attrs: str | None) -> list[IValidatorChain] | IValidatorChain:
        match option_name:
            case FilterTag.KEEP_COMMON_OBJ_CHARS.value:
                return [
                    ObjectStrategy(SpeakerRules.OBJECT_BASIC.value),
                    IValidatorChainSolo(BuiltInSpeakerRules.NARRATOR.value),
                ]
            case FilterTag.KEEP_ITALIC.value:
                return [
                    cls.__dialogue_filter(DialogueRules.ITALIC.value, img_attrs),
                    ObjectStrategy(SpeakerRules.OBJECT_ITALIC.value),
                ]
            case FilterTag.KEEP_PARENTHESIS.value:
                return [
                    cls.__dialogue_filter(DialogueRules.PARENTHESIS.value, img_attrs),
                    ObjectStrategy(SpeakerRules.OBJECT_PARENTHESIS.value),
                ]
            case FilterTag.KEEP_COMMON_QUOTED_CHARS.value:
                return IValidatorChainSolo(SpeakerRules.CHARACTER_BASIC.value)
            case FilterTag.KEEP_EMPTY_OBJ_CHARS.value:
                return ObjectStrategy(SpeakerRules.OBJECT_NONE.value)
            case FilterTag.KEEP_EXPRESSION_CUES.value:
                return [
                    cls.__dialogue_filter(DialogueRules.EXPRESSION_CUE_TILDA.value, img_attrs),
                    cls.__dialogue_filter(DialogueRules.EXPRESSION_CUE_ASTERISK.value, img_attrs),
                    cls.__dialogue_filter(DialogueRules.CUE_ASTERISK_PARENTHESIS.value, img_attrs),
                    cls.__dialogue_filter(DialogueRules.CUE_TILDA_PARENTHESIS.value, img_attrs),
                ]
            case FilterTag.KEEP_PUNCTUATIONS.value:
                return [
                    cls.__dialogue_filter(DialogueRules.ONLY_PUNCTUATION.value, img_attrs),
                    cls.__dialogue_filter(DialogueRules.PUNCTUATION_PARENTHESIS.value, img_attrs),
                ]
            case FilterTag.KEEP_EMPTY_QUOTED_CHARS.value:
                return IValidatorChainSolo(SpeakerRules.CHARACTER_NONE.value)
            case FilterTag.KEEP_GUILLEMETS.value:
                return [
                    cls.__dialogue_filter(DialogueRules.GUILLEMET_SINGLE.value, img_attrs),
                    cls.__dialogue_filter(DialogueRules.GUILLEMET_DOUBLE.value, img_attrs),
                ]
            case FilterTag.KEEP_NVL.value:
                return [
                    ObjectStrategy(SpeakerRules.NVL_BASIC.value),
                    IValidatorChainSolo(BuiltInSpeakerRules.NVL.value),
                ]
            case FilterTag.KEEP_COMMON_PARENTHETICALS.value:
                return cls.__dialogue_filter(DialogueRules.PARENTHETICAL_BASIC.value, img_attrs)
            case _:
                return IValidatorChainSolo(DialogueRules.BASIC.value)

    @staticmethod
    def __escape(args, arg_filter_val: list[str] | None) -> str | list[str] | None:
        """Convert filter value into a literal expression if '--regex' is enabled."""
        if not arg_filter_val:
            return arg_filter_val
        if not args.regex:
            for i in range(len(arg_filter_val)):
                arg_filter_val[i] = re.escape(arg_filter_val[i])
            return arg_filter_val
        else:
            return "|".join(arg_filter_val)

    @classmethod
    def __narg_filter(
        cls,
        validator,
        arg_filter: str | list[str] | None,
        filter_name: str,
        rule_type: type[Rule] | type[DialogueRule],
        img_attrs: str | None = None,
    ):
        if not arg_filter:
            return validator
        if type(arg_filter) is str:
            # Regex is On
            rule = rule_type(arg_filter)
            if img_attrs and isinstance(rule, DialogueRule):
                rule = rule.with_img_attr(img_attrs)
            validator.next_validator = cls.__narg_validators[filter_name](rule)
        else:
            # Regex is Off
            arg_filter_len = len(arg_filter)
            for i in range(arg_filter_len):
                rule = rule_type(arg_filter[i])
                if img_attrs and isinstance(rule, DialogueRule):
                    rule = rule.with_img_attr(img_attrs)
                validator.next_validator = cls.__narg_validators[filter_name](rule)
                if i < arg_filter_len - 1:
                    validator = validator.next_validator
        return validator.next_validator

    @classmethod
    def __quote_filters(cls, args: Namespace):
        current_validator: IValidatorChain | None = None
        for validator in cls.__quote_validators:
            if not current_validator:
                args.quote_validator = validator
                current_validator = args.quote_validator
            else:
                current_validator.next_validator = validator
                current_validator = current_validator.next_validator

        current_validator = cls.__quote_nargs(
            current_validator, cls.__escape(args, args.text_tags), IValidatorChainSolo, QuoteRules.TEXT_TAG.value
        )

    @staticmethod
    def __quote_nargs(
        validator, arg_filter: str | list[str] | None, filter_type: type[IValidatorChain], rule_type: type[Rule]
    ):
        if not arg_filter:
            return validator
        if type(arg_filter) is str:
            # Regex is On
            rule = rule_type(arg_filter)
            validator.next_validator = filter_type(rule)
        else:
            # Regex is Off
            arg_filter_len = len(arg_filter)
            for i in range(arg_filter_len):
                rule = rule_type(arg_filter[i])
                validator.next_validator = filter_type(rule)
                if i < arg_filter_len - 1:
                    validator = validator.next_validator
        return validator.next_validator

    @staticmethod
    def __file_filters(args):
        """Convert parsed file filters into a FileFilter object.

        This has the side effect of placing the results in args.file_filter.

        Args:
            args: Namespace class containing parsed arguments.
        """
        if args.valid_dirs or args.valid_files or args.valid_globs:
            args.file_filter = ValidRenpyFilter(args.valid_dirs, args.valid_files, args.valid_globs)
        else:
            args.file_filter = InvalidRenpyFilter(args.invalid_dirs, args.invalid_files, args.invalid_globs)
