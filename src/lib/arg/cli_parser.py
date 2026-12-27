"""Provides a 'CLIParser' class for parsing arguments from the command line.

This module defines a class, 'CLIParser', which encapsulate methods and attributes for
extracting command line arguments from the command line interface.
"""

import argparse
import pathlib
import os
from importlib.metadata import version
from typing import Any

from lib.arg.actions import *
from lib.custom_types import FilterTag, GeneralTag, EnhanceTag, SearchTag


class CLIParser:
    """Represents a class for parsing arguments from the command line.

    CLIParser parses arguments from the command line and provides the results.
    """

    def __init__(self):
        self.__version_num = version("nonarrate")
        self.__setup()

    def __setup(self):
        self.__init_parser()
        self.__init_parser_groups()
        self.__configure_opts()

    def __init_parser(self):
        self.__parser = argparse.ArgumentParser(
            prog="nonarrate",
            description="Remove narration & thoughts from Ren'Py visual novel games.",
        )

    def __init_parser_groups(self):
        self.__search_group = self.__parser.add_argument_group("File Search", "Limits searching for .rpy files.")
        self.__enhance_filter_group = self.__parser.add_argument_group(
            "Filter Enhancements", "Enhances existing filters."
        )
        self.__disable_filter_group = self.__parser.add_argument_group(
            "Disable Filters", "Disables filter types nonarrate enables by default."
        )
        self.__custom_filter_group = self.__parser.add_argument_group(
            "Custom Filters", "User specified narration to remove."
        )

    def __configure_opts(self):
        self.__add_arg(
            "folder_or_file",
            metavar="Folder of *.rpy files OR errors.txt",
            type=pathlib.Path,
            help="Removes narration from .rpy files OR fix errors from errors.txt file",
        )
        self.__add_arg(
            "-p",
            GeneralTag.PAUSES.value,
            action="store_true",
            help="Show removed narrated scenes by pausing.",
        )
        self.__add_arg(
            "-v",
            GeneralTag.VERSION.value,
            action="version",
            version="%(prog)s " + self.__version_num,
        )
        self.__add_arg(
            "-b",
            GeneralTag.BACKUP.value,
            action="store_true",
            help="Create backups of .rpy files alongside original files",
        )
        self.__add_arg(
            "-r",
            GeneralTag.RESTORE.value,
            action="store_true",
            help="Restore .rpy files to their original state from backups, .rpybu files",
        )
        self.__add_arg("-s", GeneralTag.STATS.value, action="store_true", help="Write stats to a file, 'stats.json'")
        self.__add_arg(
            "-j",
            GeneralTag.JOBS.value,
            metavar="NUMBER_OF_WORKERS",
            type=int,
            default=min(32, (os.cpu_count() or 1) * 4),
            help="Maximum number of workers to use for I/O tasks.",
        )
        self.__add_search_arg(
            SearchTag.VALID_DIRS.value,
            "--vd",
            action=AppendUnique,
            metavar="FOCUS_FOLDERS",
            help="Tell nonarrate the specified folder(s) are valid to look through.",
        )
        self.__add_search_arg(
            SearchTag.INVALID_DIRS.value,
            "--ind",
            action=AppendUnique,
            default={
                "tl",
                "menu",
                "gui",
                "saves",
                "images",
                "cache",
                "fonts",
                "font",
                "voices",
                "voice",
                "functions",
                "music",
                "audio",
                "gallery",
                "Gallery",
                "graphics",
                "graphic",
                "videos",
                "video",
                "sounds",
                "sound",
                "movie",
                "movies",
                "python-packages",
                "shaders",
                "screens",
                "sfx",
                "ui",
                "UI",
                "libs",
                "libraries",
                "replay",
                "replays",
                "cg",
                "bgm",
                "bg",
                "anim",
                "animations",
                "vi",
                "vo",
                "img",
                "camera",
                "director",
            },
            metavar="IGNORE_FOLDERS",
            help="Ignore specified subfolders when looking for .rpy files",
        )
        self.__add_search_arg(
            SearchTag.VALID_FILES.value,
            "--vf",
            action=AppendUniqueLower,
            metavar="FOCUS_FILES",
            help="Tell nonarrate to use these specified .rpy files.",
        )
        self.__add_search_arg(
            SearchTag.INVALID_FILES.value,
            "--inf",
            action=AppendUniqueLower,
            default={
                "00warper",
                "audio",
                "background",
                "backgrounds",
                "cgs",
                "chapterselect",
                "cursor",
                "custom_settings",
                "disclaimer",
                "extras",
                "gui",
                "hsceneselect",
                "keybindings",
                "keymap",
                "kinetic_text_tags",
                "movie",
                "movies",
                "options",
                "patchcheck",
                "phonetexting",
                "saves",
                "scenes",
                "transitions",
                "video",
                "videos",
                "wipes",
                "wordcounter",
                "y_outline",
            },
            metavar="IGNORE_FILES",
            help="Ignore specified [files] when looking for .rpy files. Case-insensitive",
        )
        self.__add_search_arg(
            SearchTag.VALID_GLOBS.value,
            "--vg",
            action=AppendUnique,
            metavar="VALID_FILE_GLOBS",
            help="Use specified [files] using glob syntax.",
        )
        self.__add_search_arg(
            SearchTag.INVALID_GLOBS.value,
            "--ing",
            action=AppendUnique,
            default={
                "*[ _]gui",
                "*[Aa]nimation*",
                "*[Dd]ebug*",
                "*[Ff]unction?",
                "*[Gg]allery*",
                "*[Ss]prite*",
                "*[Ss]tyle*",
                "*[Tt]ransform*",
                "*camera*",
                "*effect*",
                "*highlight",
                "*[Ii]mage*",
                "*minigame*",
                "*replay*",
                "*screen*",
                "*viewer*",
                "[Aa][Tt][Ll]_*",
                "[Aa]ction[Ee]ditor*",
                "[Cc]redit*",
                "[Mm]usic*",
                "[Rr]eplay*",
                "[Vv]oice*",
                "*achievement*",
                "gui[ _]*",
            },
            metavar="IGNORE_FILE_GLOBS",
            help="Ignore specified [files] using glob syntax.",
        )
        self.__add_enhance_arg(
            "-e",
            EnhanceTag.REGEX.value,
            action="store_true",
            help="Enable regular expressions when specifying filter values.",
        )
        self.__add_enhance_arg(
            EnhanceTag.IMAGE_ATTRIBUTES.value,
            metavar="IMAGE_ATTRIBUTE_NAMES",
            nargs="*",
            help="Specify which dialogue with image attribute should be recognized and checked for narration.",
        )
        no_filters: dict[str, str] = {
            FilterTag.KEEP_NARRATION.value: "Keep dialogues that don't have a speaker",
            FilterTag.KEEP_COMMON_OBJ_CHARS.value: "Keep common [default narrators] that are saved to a Character object",
            FilterTag.KEEP_ITALIC.value: "Keep fully italic dialogues",
            FilterTag.KEEP_PARENTHESIS.value: "Keep dialogue fully wrapped in a parenthesis",
            FilterTag.KEEP_COMMON_PARENTHETICALS.value: "Keep dialogue beginning with a word/phrase wrapped in a parenthesis",
            FilterTag.KEEP_COMMON_QUOTED_CHARS.value: "Keep common [default narrators] speakers defined in quotes and not saved to a Character object",
            FilterTag.KEEP_EMPTY_OBJ_CHARS.value: "Keep empty Character objects.",
            FilterTag.KEEP_EXPRESSION_CUES.value: "Keep expression cues. Ex: *smiles*, ~raises eyebrows~.",
            FilterTag.KEEP_PUNCTUATIONS.value: "Keeps dialogue containing only punctuation marks. Ex: '......'",
            FilterTag.KEEP_EMPTY_QUOTED_CHARS.value: "Keeps empty quoted speakers not saved to a Character object.",
            FilterTag.KEEP_GUILLEMETS.value: "Keeps dialogue surrounded by Guillemets (double & single).",
            FilterTag.KEEP_NVL.value: "Keeps NVL-Mode narrator.",
        }
        self.__add_no_filters(no_filters)
        self.__add_custom_filter_arg(
            FilterTag.TEXT_TAGS.value,
            "--tt",
            metavar="TAG_NAMES",
            nargs="*",
            help="Removes dialogue wrapped entirely in a custom text tag. Ex:{t}..{/t}",
        )
        self.__add_custom_filter_arg(
            FilterTag.QUOTED_CHARS.value,
            "--qc",
            metavar="SPEAKER_NAMES",
            nargs="*",
            help="Removes speaker(s) surrounded by quotes.",
        )
        self.__add_custom_filter_arg(
            FilterTag.OBJ_CHARS.value,
            "--oc",
            metavar="SPEAKER_OBJECT_NAMES",
            nargs="*",
            help="Removes speaker(s) saved to a Character object by their 'in-game' name.",
        )
        self.__add_custom_filter_arg(
            FilterTag.RENPY_VARS.value,
            "--rv",
            metavar="RENPY_VARIABLE_NAMES",
            nargs="*",
            help="Removes speaker(s) by their variable name 'defined' by Ren'Py syntax, 'define' or 'default'",
        )
        self.__add_custom_filter_arg(
            FilterTag.PYTHON_VARS.value,
            "--pv",
            metavar="PYTHON_VARIABLE_NAMES",
            nargs="*",
            help="Removes speaker(s) by their variable name 'defined' by Python syntax, '$'",
        )
        self.__add_custom_filter_arg(
            FilterTag.PARENTHETICALS.value,
            "--ptc",
            metavar="WORDS_OR_PHRASES",
            nargs="*",
            help="Remove dialogues beginning with a parenthesis containing a word/phrase.",
        )
        self.__add_custom_filter_arg(
            FilterTag.SPEAKER_VARS.value,
            "--sv",
            metavar="SPEAKER_VARIABLE_NAMES",
            nargs="*",
            help="Removes speaker(s) by their variable name.",
        )

    def __add_no_filters(self, optnames: dict[str, str]):
        has_default = False
        initial_default = set(optnames)
        for optname, helpMsg in optnames.items():
            if not has_default:
                self.__add_disable_filter_arg(
                    optname,
                    dest="narr_types",
                    action=RemoveUniqueConst,
                    const=optname,
                    default=initial_default,
                    help=helpMsg,
                )
                has_default = True
            else:
                self.__add_disable_filter_arg(
                    optname,
                    dest="narr_types",
                    action=RemoveUniqueConst,
                    const=optname,
                    help=helpMsg,
                )

    def __add_arg(self, *args, **kwargs: Any):
        self.__parser.add_argument(*args, **kwargs)

    def __add_disable_filter_arg(self, *args, **kwargs: Any):
        self.__disable_filter_group.add_argument(*args, **kwargs)

    def __add_custom_filter_arg(self, *args, **kwargs: Any):
        self.__custom_filter_group.add_argument(*args, **kwargs)

    def __add_search_arg(self, *args, **kwargs: Any):
        self.__search_group.add_argument(*args, **kwargs)

    def __add_enhance_arg(self, *args, **kwargs: Any):
        self.__enhance_filter_group.add_argument(*args, **kwargs)

    def parse_args(self, *args):
        """Parses a set of command arguments.

        Parses a list of commands. If *args isn't provided, user input from the
        command line is parsed instead.

        Args:
            *args: a collection of command arguments

        Returns:
            A Namespace object containing all parsed commands and their values.
        """
        return self.__parser.parse_args(*args)
