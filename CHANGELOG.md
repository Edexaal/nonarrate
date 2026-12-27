# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [7.4.2] - 2026-12-27

### Changed

- Adjust existing file glob in invalid list
- Add more folders to invalid list

### Fixed

- Correct `--keep-common-obj-chars` to recognize common narrator names in uppercase forms

## [7.4.1] - 2026-12-14

### Changed

- Add more file globs to invalid list

## [7.4.0] - 2026-12-11

### Added

- New option: `--speaker-vars`. Removes any speaker variable in a dialogue regardless if its defined or not.

```bash
# Removes all dialogue with the variable named 'tom'
nonarrate game/ --speaker-vars tom
```

```renpy
tom "Hey! This is a dialogue sequence." # This dialogue will be removed
nicole "This is another dialogue."
```

### Changed

- Add more files to invalid list

### Fixed

- Fix error parsing for Ren'Py 6.x+ `errors.txt` file

## [7.3.0] - 2026-11-30

### Changed

- `--keep-parenthesis`: Add support for parenthesis created using `what_prefix` and `what_suffix` through `Character()`

## [7.2.1] - 2026-11-25

### Fixed

- Fix default narrators in parentheticals not being recognized as narration.

## [7.2.0] - 2026-11-25

### Changed

- Support punctuation and parenthesis pair.

```renpy
mc "... (It's way too quiet here.)"
mc "!!!!!!!!!!!! (It's way too quiet here.)"
mc "????? (It's way too quiet here.)"
```

## [7.1.0] - 2026-11-24

### Changed

- Support `Character()` with empty value for `name=` parameter.

```renpy
define n = Character(name="   ")
```

### Fixed

- Update help message for `--img-attrs`

## [7.0.0] - 2026-11-21

### Added

- New option: `--img-attrs`. Basic support for dialogue with image attributes. See [Renpy Docs](https://www.renpy.org/doc/html/dialogue.html#say-with-image-attributes).

```renpy
# Supported Formats
mc smile "This is a dialogue"
mc -smile "This is a dialogue"
mc @ concerned "This is a dialogue"
mc @ -concerned "This is a dialogue"
```

### Changed

- Rename JSON keys for clarity when dumping using `--stats`.
- Most dialogue filters now ignore casing
- Support dialogue with **expression cue** and **parenthesis** combo.

```renpy
mc "*gasps* (Maybe he didn't like it after all.)"
mc "~yawn~ (This is quite boring...)"
```

### Patch

- Add new file name to invalid list
- Update help message for `--regex`

## [6.4.1] - 2026-11-11

### Changed

- Add more files to ignore list

### Fixed

- Fix: Image references are mistaken as narration

## [6.4.0] - 2026-11-09

### Changed

- Support `Character()` assigned to a [`character` store](https://www.renpy.org/doc/html/dialogue.html#the-character-store).

**Syntax**: `character.<named-store>`

```renpy
define character.eva = Character("Eva", ...)
```

- Expression cues have multi-line support

```renpy
# This is now considered narration and will be removed, unless `--keep-cues` is used
mc "~~This is a completely new dialogue schema of 
someone talking on multiple different lines. This is very
neat, yes?~~"
```

- Increase number of cue symbols needed to be seen as narration by nonarrate. Before it was only 1-2

```renpy
mc "*********SSnnnnooorrrreee!!!*******"
```

- Add more folders to ignored list
- Add more files to ignored list

## [6.3.2] - 2026-10-27

### Fixed

- Fix invalid glob for file names containing `function`

## [6.3.1] - 2026-10-26

### Changed

- Add more files to invalid file list

### Fixed

- Fix empty object chars incorrectly considering valid character objects are invalid

## [6.3.0] - 2026-09-20

### Changed

- `--keep-italics` supports dialogues containing multiple italic tags (`{i}`). So long as the dialogue starts with and ends with an italic tag.

```renpy
# Supported dialogues 
# Syntax: "{i}.....{i or /i}"
mc "{i}I wonder why I feel this way, {i} and what it all means.{i}"
mc "{i}I wonder why I feel this way{/i}, {i} and what it all means.{/i}" with vpunch
```

### Fixed

- Fix `--version` throwing error instead of showing current version.

## [6.2.0] - 2026-09-19

### Added

- **New** `--keep-common-parentheticals`: Removes dialogues beginning with a parenthesis containing any of the common descriptors found in [Default_Narrators.md](https://github.com/ZimCodes/nonarrate/blob/main/DEFAULT_NARRATORS.md)

```renpy
mc "(Thoughts) I must have fallen asleep."
```

- **New** `--parentheticals`: Removes dialogues beginning with a parenthesis containing a specified descriptor.

 ```renpy
mc "(Whispers) I've got to remind myself to never do that again."
```

## [6.1.0] - 2026-09-15

### Changed

- `--stats` now includes list of modified files

## [6.0.0] - 2026-09-14

### Added

- **New** `--restore` option: Restores the original state of .rpy files using
their backups.

### Changed

- `--backup` is now a switch.  In other words, no longer takes arguments.
- Backups are now placed alongside the location of their original file.
  - Backup files: `*.rpybu`
- Add more files to invalid files list

## [5.2.1] - 2026-09-12

### Fixed

- fix dialogue options ignoring lines with speaker and dialogue _without_ space as separator.

```renpy
# Example 1
mc"That arrow almost hit me! Better be on guard."
# Example 2
"Main Character""That arrow almost hit me! Better be on guard."
```

## [5.2.0] - 2026-08-31

### Changed

- All dialogue options support inclusion of `id` clause. **REFs**: [Complex Translations Tips](https://www.renpy.org/doc/html/translation.html#tips) | [Say Statement: `id` clause](https://www.renpy.org/doc/html/changelog.html#say-statement-id-clause)

```renpy
na "(Where did it go? Was it the wind?)" id d2_day_d313d317
```

- add more invalid glob

## [5.1.0] - 2026-08-25

### Changed

- `--keep-nvl` & `--keep-common-obj-chars` now also removes the [reserved (builtin) names](https://www.renpy.org/doc/html/reserved.html#reserved-names) for narrators:
  - `nvl_narrator` -> Builtin narrator for [NVL Mode](https://www.renpy.org/doc/html/nvl_mode.html#nvl-mode-tutorial)
  - `narrator` -> Builtin narrator for ADV-Mode (default mode)
- Invalidate more files
- Improve help message for filters by dividing them into more categories

### Fixed

- Fix functionality of `--valid-files`. Specifying `--valid-files` without `--valid-dirs` causes _all_ **directories** to automatically be valid. `valid-files` will now _only_ consider the **current directory** valid. For example:

```bash
# nonarrate will only look inside 'game' dir for the valid file 'script'. No subdirectories are looked at!
nonarrate game/ --valid-files script
```

## [5.0.0] - 2026-07-29

### Added

- **New option**: `--python-vars`. Removes narration by their variable name. the variable name must be definied by their **Python** syntax, `$`.

```renpy
myvar = ...
```

 `--no-custom-char-var-objs`, now called `--renpy-vars`, is the same as `--python-vars` except the variable name must be defined by **Ren'Py** syntax.

```renpy
define myvar = ...
```

- Support `extend`  speakers. See [Ren'Py Special Characters](https://www.renpy.org/doc/html/dialogue.html#special-characters)

### Changed

- Rename all options to better reflect their functionality.
- Add more files to invalid list

## [4.5.1] - 2026-07-21

### Changed

- Add more files and folders to invalid list

## [4.5.0] - 2026-07-21

### Changed

- `--no-custom-char-var-objs` now supports variables created through Python

```python
narr = Character(....)
```

## [4.4.1] - 2026-07-16

### Fixed

- update help message for `--valid-dirs`
- fix: corrects behaviour of `--valid-globs/files` options

## [4.4.0] - 2026-07-14

### Changed

- `--narr` supports the inclusion of special character [`centered`](https://www.renpy.org/doc/html/dialogue.html#special-characters)

```renpy
# Example dialogue
centered "Today was a day like any other."
```

- Add invalid folder to list

## [4.3.0] - 2026-07-10

### Added

- **New option**: `--nvl` removes narrator from [NVL Mode](https://www.renpy.org/doc/html/nvl_mode.html)

### Changed

- Update invalid file list

## [4.2.0] - 2026-07-06

### Changed

- Basic narration filter supports all escaped characters
- Adds more invalid files.

## [4.1.0] - 2026-06-05

### Added

- **New filter**: Guillemets (`‹`,`›`,`«`,`»`)

### Changed

- Support filtering guillemets inside multi line triple quote dialogues.

## [4.0.2] - 2026-06-02

### Changed

- add more invalid globs and files

### Fixed

- fix: ignore non-atl blocks that has an atl keyword

## [4.0.1] - 2026-06-01

### Changed

- Add more invalid folders, files, and globs

### Fixed

- **Fix:** error fixer retrieving incorrect file path if it contains the word, `game`

## [4.0.0] - 2026-05-29

### Changed

- **Rename:** `--italic-narr` -> `--italic`
- **Rename:**  `--parenthesis-narr` -> `--parenthesis`
- **Rename:** `--basic-narr` -> `--narr`
- Add defaults for invalid file globs

### Fixed

- fix: `--invalid-globs` not ignoring matching files.
- fix: All flag type filter options being used even if filter is not being provided by user.

## [3.3.3] - 2026-05-29

### Changed

- basic narration filter now supports escaped double/single quotes.

```renpy
"Hurry up! \"7:00\" is arriving soon!"
'Hurry up! \'7:00\' is arriving soon!'
```

## [3.3.2] - 2026-05-28

### Changed

- add more invalid files
- dialogue filters now supports dialogues ending with [say arguments](https://www.renpy.org/doc/html/dialogue.html#say-with-arguments)

```renpy
narr "Hello, World" (window_background="......")
```

## [3.3.1] - 2026-05-27

### Changed

- Add more invalid folders/files

### Fixed

- fix: `--vd` does not behave correctly when dealing with folders.
- improve removal of inline comments before evaluating dialogue
- handle error message when no files are operated on (empty files included).

## [3.3.0] - 2026-05-26

### Changed

- Filters support spaces between a custom tag and its type. Ex: `{tag} {i}This is a dialogue sequence.{/i} {/tag}`
- Merge multiline single and triple quotes together into a single _quotes_ operation.
- Add more invalid files

### Fixed

- fix: subdirectories of ignored parent folders are still traversed.
- fix: only the first line of a multiline single quote is removed when it should be the entire multiline.

## [3.2.0] - 2026-05-22

### Changed

- Support for older `Character` object variant, [`DynamicCharacter()`](https://renpy.org/wiki/renpy/chs/doc/reference/functions/DynamicCharacter)

### Fixed

- Remove inline comments from a line before checking for narration.

## [3.1.1] - 2026-05-22

### Fixed

- Fix `--valid-glob` option not working at all
- Make checking for valid and invalid folders stricter

## [3.1.0] - 2026-05-22

### Added

- Support filtering narration found in the middle of a triple quote.
- **New option:** `--valid-files`. Focus only on specified files. **Takes precedence over all** `--invalid-*` **options**
- **New option:** `--valid-dirs`. Focus only on the specified folders. **Takes precedence over all** `--invalid-*` **options**
- **New option:** `--valid-globs`. Focus only on specified files using [file globs](https://docs.python.org/3/library/fnmatch.html). **Takes precedence over all** `--invalid-*` **options**

### Changed

- Add more invalid folders/files
- Notify users when stats are being exported to json when `--stats` is active

## [3.0.0] - 2026-05-19

### Changed

- **Breaking Change:** `--periods` is replaced with `--punctuations`.
  - **Only period filter** has been tranformed to include filtering out sentence-ending punctuation marks, `.?!`. New name is **Only punctuations filter**. Ex: `mc "????"`
- **Basic character** and **object filters** both include new _default narrators_, `inner voice` and `inner monologue`.
- Add more invalid folders
- Add 2 more default narrators: `inner voice` and `inner monologue`.

### Fixed

- Fix: `--invalid-files` not filtering correctly when user inputs a value with capital letters.

## [2.10.1] - 2026-05-13

### Changed

- Add more invalid folders and files
- **Improve parenthesis filter**:  Support for parenthesis surrounded by escaped quotes. `\"(.......)\"`
  - Ex: `mc "\"(Why is thinking so hard!)\""`

## [2.10.0] - 2026-05-13

### Added

- **New option**: `-s`, `--stats`. Export resulting statistical data to a file called, `stats.json`.

### Changed

- `--invalid-files` option is now **case-insensitive**. Ex: `credit` is the same as `CrediT` or `CREDit`
- More invalid files

### Fixed

- Improve spacing of printing stats to terminal
- Clarify help message of `--invalid-files`

## [2.9.1] - 2026-05-12

### Changed

- **Fix:** if a valid triple quote never ends in a triple quote, all subsequent lines automatically become valid. Even when these lines are narration and introspection lines.

### Fixed

- Invalidate more files

## [2.9.0] - 2026-05-08

### Changed

- **Italic filter improvement**:  Handle case where `Character()` object contains a `what_prefix={i}` argument.
- Invalidate more folders

### Fixed

- **Error Fixer**:  Improve resolving error type,  `indentation mismatch`

## [2.8.2] - 2026-05-07

### Fixed

- Improve handling of triple quote dialogue `"""`

## [2.8.1] - 2026-05-05

### Changed

- Refactor handling the removal of narration and introspection
- Improve detection of choice menus with an expression added to it. Ex: `menu my_label1a:`
- Refactor code involving filtering invalid files and folders

### Fixed

- **Fix:** subsequent _Animation and Transformation Language_ statements not being ignored.
- **Fix:** rename `alt` -> `atl`, which is the appropriate acronym for  _Animation and Transformation Language_

## [2.8.0] - 2026-05-03

### Added

- **New default filter:** _CharacterNoneStrategy_.
  - By default, nonarrate will remove empty-quoted speakers. Use `--none-char` to keep this dialogue type. `"" "Hi, there! I am a blank speaker!"`

### Changed

- Invalidate more files

### Fixed

- _Fix:_ Retrieving defined character objects that starts with spaces.

## [2.7.0] - 2026-04-30

### Added

- **New default filter**: _OnlyPeriods_, Erases dialogue containing only periods. Ex: `mc "......."`

## [2.6.0] - 2026-04-30

### Changed

- Parenthesis filter now supports removing narration with escaped parentheses: `\(` and `\)`

## [2.5.0] - 2026-04-29

### Changed

- Add support for triple-quote narration.

```python
# Example
"""
This is once again
another form of narration discovered.
"""
```

- Dialogue filters will now operate even when custom tags are the parent. **Examples**:
  - `narr "{tag}(This is a narration dialogue){/tag}"`
  - `narr "{tag}{i}This is a narration dialogue{/i}{/tag}"`
  - `narr "{tag}*This is a narration dialogue*{/tag}"`
  - `narr "{tag}~This is a narration dialogue~{/tag}"`

- Invalidate more folders

### Fixed

- Improve logic for keeping narration before a choice menu

## [2.4.0] - 2026-04-26

### Added

- Add new shorthands for `--invalid-*` options

### Changed

- Add more invalid files/folders

### Fixes

- **fix:** `achievements` file not being ignored.

## [2.3.0] - 2026-04-24

### Added

- New filter: **Object Variable Filter**.
  - This filter allows you to filter out  narrators saved to a character object using their variable name. For instance, the variable name, `se`,  in `se "Samuel was quite hungry, today!"`

## [2.2.2] - 2026-04-24

### Changed

- Add more files/folders to invalid list

### Fixed

- Empty lines are no longer recorded for previous line info

## [2.2.1] - 2026-04-21

### Changed

- Improved italic filters
- Add more invalid files

## [2.2.0] - 2026-04-16

### Added

- **New option**: `--invalid-globs`. Provides glob support for ignoring invalid files. _Can be used alongside_ `--invalid-files`, _if prefer._

### Fixed

- Remove extra verbose when using `--version` option

## [2.1.6] - 2026-04-13

### Changed

- Improve removal of sequential duplicate pause statements by taking into account empty lines.

## [2.1.5] - 2026-04-10

### Changed

- Adds support for `**` expression cues.
  - Example: `**Smiles**`

## [2.1.4] - 2026-04-07

### Changed

- Reduce message verbosity
- Improve verbose messaging
- All filters support dialogue containing [with](www.renpy.org/doc/html/screen_actions.html#With) clause
- Narrator remover now recognizes dialogue sequences ending in a **with** clause

### Fixed

- Prevent filtering out [Animation and Translation Language (ATL)](https://www.renpy.org/doc/html/transforms.html#atl-animation-and-transformation-language) blocks.

## [2.1.3] - 2026-04-06

### Changed

- Improve **object_none_item** filter: Takes into account spaces.

## [2.1.2] - 2026-04-06

### Fixed

- _(if present)_ Keep multiline narration immediately **before** a choice menu appears.

## [2.1.1] - 2026-04-05

### Changed

- Add Multi-line support for all dialogue filters except expression cues
- Add single quote support for all dialogue filters
- Add multi line support for _character_strategy_ filter
- Add single quote support for _character_strategy_ filter
- Improve all dialogue filters by recognizing lines ending in a period, exclamation point, question mark, and/or spaces.
- Improve pause filtering to remove duplicate pauses created the python way, `renpy.pause()`

## [2.1.0] - 2026-04-02

### Changed

- Improve **expression cue** strategy. Now incorporates expression cues surrounded by tilda, `~`, instead of usual asterisk, `*`.

```renpy
mc "~gasps~"
```

## [2.0.0] - 2026-03-28

### Added

- Expression cue filter is now enabled by default. `--no-cues` -> `--cues`

### Changed

- Improve full help message
- **object_none_item** filter: Incorporates single quotes into its strategy
- **object_none_item** filter: Filter out Character objects with empty translation functions, e.g. `_()` or `_("")`
- Update removal stats display
- **All** filters: Multi-line narrations are now detected and filtered out
- Comments at the start of a .rpy file are now removed

## [1.1.1] - 2026-03-27

### Fixed

- Fix `max_workers` always equaling `0`

## [1.1.0] - 2026-03-27

### Added

- New filter option, `--no-cues`: removes lines that only consists of \*_expression cues_\*
- New option `--jobs, -j`: to specify number of threads to use during I/O tasks
- Display removal statistics

[7.4.2]: https://github.com/Edexaal/nonarrate/compare/v7.4.1...v7.4.2
[7.4.1]: https://github.com/Edexaal/nonarrate/compare/v7.4.0...v7.4.1
[7.4.0]: https://github.com/Edexaal/nonarrate/compare/v7.3.0...v7.4.0
[7.3.0]: https://github.com/Edexaal/nonarrate/compare/v7.2.1...v7.3.0
[7.2.1]: https://github.com/Edexaal/nonarrate/compare/v7.2.0...v7.2.1
[7.2.0]: https://github.com/Edexaal/nonarrate/compare/v7.1.0...v7.2.0
[7.1.0]: <https://github.com/Edexaal/nonarrate/compare/v7.0.0...v7.1.0>
[7.0.0]: <https://github.com/Edexaal/nonarrate/compare/v6.4.1...v7.0.0>
[6.4.1]: <https://github.com/Edexaal/nonarrate/compare/v6.4.0...v6.4.1>
[6.4.0]: <https://github.com/Edexaal/nonarrate/compare/v6.3.2...v6.4.0>
[6.3.2]: <https://github.com/Edexaal/nonarrate/compare/v6.3.1...v6.3.2>
[6.3.1]: <https://github.com/Edexaal/nonarrate/compare/v6.3.0...v6.3.1>
[6.3.0]: <https://github.com/Edexaal/nonarrate/compare/v6.2.0...v6.3.0>
[6.2.0]: <https://github.com/Edexaal/nonarrate/compare/v6.1.0...v6.2.0>
[6.1.0]: <https://github.com/Edexaal/nonarrate/compare/v6.0.0...v6.1.0>
[6.0.0]: <https://github.com/Edexaal/nonarrate/compare/v5.2.1...v6.0.0>
[5.2.1]: <https://github.com/Edexaal/nonarrate/compare/v5.2.0...v5.2.1>
[5.2.0]: <https://github.com/Edexaal/nonarrate/compare/v5.1.0...v5.2.0>
[5.1.0]: <https://github.com/Edexaal/nonarrate/compare/v5.0.0...v5.1.0>
[5.0.0]: <https://github.com/Edexaal/nonarrate/compare/v4.5.1...v5.0.0>
[4.5.1]: <https://github.com/Edexaal/nonarrate/compare/v4.5.0...v4.5.1>
[4.5.0]: <https://github.com/Edexaal/nonarrate/compare/v4.4.1...v4.5.0>
[4.4.1]: <https://github.com/Edexaal/nonarrate/compare/v4.4.0...v4.4.1>
[4.4.0]: <https://github.com/Edexaal/nonarrate/compare/v4.3.0...v4.4.0>
[4.3.0]: <https://github.com/Edexaal/nonarrate/compare/v4.2.0...v4.3.0>
[4.2.0]: <https://github.com/Edexaal/nonarrate/compare/v4.1.0...v4.2.0>
[4.1.0]: <https://github.com/Edexaal/nonarrate/compare/v4.0.2...v4.1.0>
[4.0.2]: <https://github.com/Edexaal/nonarrate/compare/v4.0.1...v4.0.2>
[4.0.1]: <https://github.com/Edexaal/nonarrate/compare/v4.0.0...v4.0.1>
[4.0.0]: <https://github.com/Edexaal/nonarrate/compare/v3.3.3...v4.0.0>
[3.3.3]: <https://github.com/Edexaal/nonarrate/compare/v3.3.2...v3.3.3>
[3.3.2]: <https://github.com/Edexaal/nonarrate/compare/v3.3.1...v3.3.2>
[3.3.1]: <https://github.com/Edexaal/nonarrate/compare/v3.3.0...v3.3.1>
[3.3.0]: <https://github.com/Edexaal/nonarrate/compare/v3.2.0...v3.3.0>
[3.2.0]: <https://github.com/Edexaal/nonarrate/compare/v3.1.1...v3.2.0>
[3.1.1]: <https://github.com/Edexaal/nonarrate/compare/v3.1.0...v3.1.1>
[3.1.0]: <https://github.com/Edexaal/nonarrate/compare/v3.0.0...v3.1.0>
[3.0.0]: <https://github.com/Edexaal/nonarrate/compare/v2.10.1...v3.0.0>
[2.10.1]: <https://github.com/Edexaal/nonarrate/compare/v2.10.0...v2.10.1>
[2.10.0]: <https://github.com/Edexaal/nonarrate/compare/v2.9.1...v2.10.0>
[2.9.1]: <https://github.com/Edexaal/nonarrate/compare/v2.9.0...v2.9.1>
[2.9.0]: <https://github.com/Edexaal/nonarrate/compare/v2.8.2...v2.9.0>
[2.8.2]: <https://github.com/Edexaal/nonarrate/compare/v2.8.1...v2.8.2>
[2.8.1]: <https://github.com/Edexaal/nonarrate/compare/v2.8.0...v2.8.1>
[2.8.0]: <https://github.com/Edexaal/nonarrate/compare/v2.7.0...v2.8.0>
[2.7.0]: <https://github.com/Edexaal/nonarrate/compare/v2.6.0...v2.7.0>
[2.6.0]: <https://github.com/Edexaal/nonarrate/compare/v2.5.0...v2.6.0>
[2.5.0]: <https://github.com/Edexaal/nonarrate/compare/v2.4.0...v2.5.0>
[2.4.0]: <https://github.com/Edexaal/nonarrate/compare/v2.3.0...v2.4.0>
[2.3.0]: <https://github.com/Edexaal/nonarrate/compare/v2.2.2...v2.3.0>
[2.2.2]: <https://github.com/Edexaal/nonarrate/compare/v2.2.1...v2.2.2>
[2.2.1]: <https://github.com/Edexaal/nonarrate/compare/v2.2.0...v2.2.1>
[2.2.0]: <https://github.com/Edexaal/nonarrate/compare/v2.1.6...v2.2.0>
[2.1.6]: <https://github.com/Edexaal/nonarrate/compare/v2.1.5...v2.1.6>
[2.1.5]: <https://github.com/Edexaal/nonarrate/compare/v2.1.4...v2.1.5>
[2.1.4]: <https://github.com/Edexaal/nonarrate/compare/v2.1.3...v2.1.4>
[2.1.3]: <https://github.com/Edexaal/nonarrate/compare/v2.1.2...v2.1.3>
[2.1.2]: <https://github.com/Edexaal/nonarrate/compare/v2.1.1...v2.1.2>
[2.1.1]: <https://github.com/Edexaal/nonarrate/compare/v2.1.0...v2.1.1>
[2.1.0]: <https://github.com/Edexaal/nonarrate/compare/v2.0.0...v2.1.0>
[2.0.0]: <https://github.com/Edexaal/nonarrate/compare/v1.1.1...v2.0.0>
[1.1.1]: <https://github.com/Edexaal/nonarrate/compare/v1.1.0...v1.1.1>
[1.1.0]: <https://github.com/Edexaal/nonarrate/compare/v1.0.0...v1.1.0>
