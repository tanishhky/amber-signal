"""Port Amber Signal to Zed, JetBrains IDEs and terminal emulators.

Every color comes from scripts/build.py, so the ports follow the VS Code
theme when its palette changes. The version comes from package.json.

Run `python3 scripts/ports.py` to rewrite:
  zed/                  Zed theme extension (extension.toml, themes/, LICENSE)
  jetbrains/resources/  JetBrains plugin sources (plugin.xml, UI theme, editor scheme)
  terminal/             iTerm2, Terminal.app and Warp color schemes
  dist/                 amber-signal-jetbrains-<version>.jar (not tracked)

The Terminal.app profile needs macOS to encode its colors; elsewhere it is skipped.
"""
import json
import plistlib
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as b  # noqa: E402  palette constants and the VS Code COLORS map

ROOT = b.ROOT
VERSION = json.loads((ROOT / "package.json").read_text())["version"]
REPO = "https://github.com/tanishhky/amber-signal"
AUTHOR = "Tanishk Yadav"
SUMMARY = "Black terminal-style theme: amber marks focus and reserved words, color marks state."

ANSI_NAMES = ["Black", "Red", "Green", "Yellow", "Blue", "Magenta", "Cyan", "White"]
ANSI = [b.COLORS["terminal.ansi" + n] for n in ANSI_NAMES]
ANSI_BRIGHT = [b.COLORS["terminal.ansiBright" + n] for n in ANSI_NAMES]
LINE_HL = b.COLORS["editor.lineHighlightBackground"]
LINE_NO = b.COLORS["editorLineNumber.foreground"]
GUIDE = b.COLORS["editorIndentGuide.background1"]
GUIDE_ACTIVE = b.COLORS["editorIndentGuide.activeBackground1"]
WHITESPACE = b.COLORS["editorWhitespace.foreground"]
FIND = b.COLORS["editor.findMatchBackground"]
WORD = "#1B2440"
WORD_STRONG = "#2A365A"


# ================================================================ helpers
def rgb(color):
    h = color.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def hexa(color, alpha=0xFF):
    """#RRGGBBAA, lowercase. A color that already carries alpha keeps it."""
    h = color.lstrip("#").lower()
    return "#" + h if len(h) == 8 else f"#{h}{alpha:02x}"


def mix(color, other, t):
    """Blend t of `other` into `color`."""
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(rgb(color), rgb(other)))


def bare(color):
    return color.lstrip("#")[:6].upper()


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


# ================================================================ zed
def zed_syntax():
    def s(color, italic=False, bold=False):
        return {"color": hexa(color), "font_style": "italic" if italic else "normal",
                "font_weight": 700 if bold else 400}

    return {
        "attribute": s(b.PROP), "boolean": s(b.AMBER, bold=True),
        "comment": s(b.COM, italic=True), "comment.doc": s(b.DOC, italic=True),
        "constant": s(b.VAR), "constant.builtin": s(b.AMBER, bold=True),
        "constructor": s(b.TYPE), "embedded": s(b.VAR),
        "emphasis": s(b.VAR, italic=True), "emphasis.strong": s(b.VAR, bold=True),
        "enum": s(b.TYPE), "function": s(b.FUNC), "function.definition": s(b.FUNC, bold=True),
        "function.decorator": s(b.DECO), "hint": s(b.COM, italic=True),
        "keyword": s(b.AMBER, bold=True), "label": s(b.AMBER_SOFT),
        "link_text": s(b.FUNC), "link_uri": s(b.FUNC, italic=True), "namespace": s(b.NS),
        "number": s(b.NUM), "operator": s(b.PUNCT), "predictive": s(b.UI_FAINT, italic=True),
        "preproc": s(b.AMBER, bold=True), "primary": s(b.VAR), "property": s(b.PROP),
        "punctuation": s(b.PUNCT), "punctuation.bracket": s(b.PUNCT),
        "punctuation.delimiter": s(b.PUNCT), "punctuation.list_marker": s(b.AMBER),
        "punctuation.markup": s(b.PUNCT), "punctuation.special": s(b.DECO),
        "selector": s(b.FUNC), "selector.pseudo": s(b.TYPE),
        "string": s(b.STR), "string.doc": s(b.DOC, italic=True), "string.escape": s(b.DECO),
        "string.regex": s(b.DECO), "string.special": s(b.DECO), "string.special.symbol": s(b.NUM),
        "tag": s(b.FUNC), "text.literal": s(b.NUM), "title": s(b.AMBER, bold=True),
        "type": s(b.TYPE), "type.class.definition": s(b.TYPE, bold=True),
        "variable": s(b.VAR), "variable.member": s(b.PROP),
        "variable.parameter": s(b.VAR, italic=True), "variable.special": s(b.SELF, italic=True),
        "variant": s(b.TYPE),
    }


def zed_style():
    st = {
        "background.appearance": "opaque",
        "border": hexa(b.EDGE), "border.variant": hexa(b.EDGE), "border.focused": hexa(b.AMBER),
        "border.selected": hexa(b.AMBER), "border.transparent": "#00000000", "border.disabled": hexa(b.EDGE),
        "elevated_surface.background": hexa(b.WELL), "surface.background": hexa(b.BLACK),
        "background": hexa(b.BLACK),
        "element.background": hexa(b.BAND), "element.hover": hexa(b.BAND_HI),
        "element.active": hexa(b.EDGE_HI), "element.selected": hexa(b.AMBER_BAND),
        "element.disabled": hexa(b.BAND), "drop_target.background": hexa(b.AMBER, 0x33),
        "ghost_element.background": "#00000000", "ghost_element.hover": hexa(b.BAND_HI),
        "ghost_element.active": hexa(b.EDGE_HI), "ghost_element.selected": hexa(b.AMBER_BAND),
        "ghost_element.disabled": "#00000000",
        "text": hexa(b.UI), "text.muted": hexa(b.UI_LABEL), "text.placeholder": hexa(b.UI_FAINT),
        "text.disabled": hexa(b.UI_FAINT), "text.accent": hexa(b.AMBER),
        "icon": hexa(b.UI_LABEL), "icon.muted": hexa(b.UI_DIM), "icon.disabled": hexa(b.UI_FAINT),
        "icon.placeholder": hexa(b.UI_FAINT), "icon.accent": hexa(b.AMBER),
        "status_bar.background": hexa(b.BAND), "title_bar.background": hexa(b.BLACK),
        "title_bar.inactive_background": hexa(b.BLACK), "toolbar.background": hexa(b.BLACK),
        "tab_bar.background": hexa(b.BAND), "tab.inactive_background": hexa(b.BAND),
        "tab.active_background": hexa(b.BLACK),
        "search.match_background": hexa(FIND), "search.active_match_background": hexa(mix(FIND, b.AMBER, 0.35)),
        "panel.background": hexa(b.BLACK), "panel.focused_border": hexa(b.AMBER),
        "panel.indent_guide": hexa(b.AMBER_GUIDE, 0x55), "panel.indent_guide_active": hexa(b.AMBER_GUIDE),
        "panel.indent_guide_hover": hexa(b.AMBER),
        "pane.focused_border": hexa(b.EDGE_HI),
        "scrollbar.thumb.background": hexa(WORD, 0x99), "scrollbar.thumb.hover_background": hexa(WORD_STRONG, 0xAA),
        "scrollbar.thumb.border": "#00000000", "scrollbar.track.background": "#00000000",
        "scrollbar.track.border": "#00000000",
        "editor.foreground": hexa(b.VAR), "editor.background": hexa(b.BLACK),
        "editor.gutter.background": hexa(b.BLACK), "editor.subheader.background": hexa(b.BAND),
        "editor.active_line.background": hexa(LINE_HL), "editor.highlighted_line.background": hexa(b.BAND_HI),
        "editor.line_number": hexa(LINE_NO), "editor.active_line_number": hexa(b.AMBER),
        "editor.hover_line_number": hexa(b.UI_DIM), "editor.invisible": hexa(WHITESPACE),
        "editor.wrap_guide": hexa(b.EDGE), "editor.active_wrap_guide": hexa(b.EDGE_HI),
        "editor.indent_guide": hexa(GUIDE), "editor.indent_guide_active": hexa(GUIDE_ACTIVE),
        "editor.document_highlight.read_background": hexa(WORD, 0x99),
        "editor.document_highlight.write_background": hexa(WORD_STRONG, 0x99),
        "terminal.background": hexa(b.BLACK), "terminal.foreground": hexa(b.VAR),
        "terminal.bright_foreground": hexa("#FFFFFF"), "terminal.dim_foreground": hexa(b.UI_DIM),
        "link_text.hover": hexa(b.AMBER),
        "version_control.added": hexa(b.ADD), "version_control.modified": hexa(b.EDIT),
        "version_control.deleted": hexa(b.ERR), "version_control.word_added": hexa(b.ADD, 0x33),
        "version_control.word_deleted": hexa(b.ERR, 0x33),
        "version_control.conflict_marker.ours": hexa(b.ADD, 0x22),
        "version_control.conflict_marker.theirs": hexa(b.FUNC, 0x22),
    }
    for name, normal, bright in zip(ANSI_NAMES, ANSI, ANSI_BRIGHT):
        key = "terminal.ansi." + name.lower()
        st[key] = hexa(normal)
        st[key.replace("ansi.", "ansi.bright_")] = hexa(bright)
        st[key.replace("ansi.", "ansi.dim_")] = hexa(mix(normal, b.BLACK, 0.4))
    status = {"conflict": b.WARN, "created": b.ADD, "deleted": b.ERR, "error": b.ERR, "hidden": b.UI_FAINT,
              "hint": b.COM, "ignored": b.UI_FAINT, "info": b.INFO, "modified": b.EDIT, "predictive": b.UI_FAINT,
              "renamed": b.FUNC, "success": b.ADD, "unreachable": b.UI_FAINT, "warning": b.WARN}
    for name, color in status.items():
        st[name] = hexa(color)
        st[name + ".background"] = hexa(color, 0x1A)
        st[name + ".border"] = hexa(color, 0x66)
    st["players"] = [{"cursor": hexa(c), "background": hexa(c), "selection": hexa(sel)}
                     for c, sel in [(b.AMBER, b.SEL), (b.EDIT, b.EDIT + "3D"), (b.ADD, b.ADD + "3D"),
                                    (b.TYPE, b.TYPE + "3D"), (b.FUNC, b.FUNC + "3D")]]
    st["accents"] = [hexa(c) for c in (b.AMBER, b.FUNC, b.TYPE, b.EDIT, b.ADD, b.DECO)]
    st["syntax"] = zed_syntax()
    return st


def build_zed():
    zed = ROOT / "zed"
    write(zed / "extension.toml", "\n".join([
        'id = "amber-signal-theme"',
        'name = "Amber Signal"',
        f'version = "{VERSION}"',
        "schema_version = 1",
        f'authors = ["{AUTHOR}"]',
        f'description = "{SUMMARY}"',
        f'repository = "{REPO}"',
    ]) + "\n")
    theme = {
        "$schema": "https://zed.dev/schema/themes/v0.2.0.json",
        "name": "Amber Signal",
        "author": AUTHOR,
        "themes": [{"name": "Amber Signal", "appearance": "dark", "style": zed_style()}],
    }
    write(zed / "themes" / "amber-signal.json", json.dumps(theme, indent=2) + "\n")
    shutil.copyfile(ROOT / "LICENSE", zed / "LICENSE")


# ================================================================ terminals
def terminal_colors():
    """Name -> color for the 16 ANSI slots plus the special colors."""
    named = {
        "Background": b.BLACK, "Foreground": b.VAR, "Bold": "#FFFFFF", "Cursor": b.AMBER,
        "Cursor Text": b.BLACK, "Selection": b.SEL, "Selected Text": b.VAR, "Link": b.AMBER,
        "Cursor Guide": LINE_HL, "Badge": b.AMBER_GUIDE,
    }
    return named, ANSI + ANSI_BRIGHT


def build_iterm(out):
    def comp(color):
        r, g, bl = (x / 255 for x in rgb(color))
        return {"Alpha Component": 1.0, "Blue Component": bl, "Color Space": "sRGB",
                "Green Component": g, "Red Component": r}

    named, ansi = terminal_colors()
    data = {f"Ansi {i} Color": comp(c) for i, c in enumerate(ansi)}
    data.update({f"{k} Color": comp(v) for k, v in named.items()})
    (out / "Amber Signal.itermcolors").write_bytes(plistlib.dumps(data, sort_keys=True))


JXA_ARCHIVE = """
ObjC.import('AppKit');
function run(argv) {
  var colors = JSON.parse(argv[0]), out = {};
  for (var k in colors) {
    var c = colors[k];
    var color = $.NSColor.colorWithSRGBRedGreenBlueAlpha(c[0], c[1], c[2], 1);
    var data = $.NSKeyedArchiver.archivedDataWithRootObjectRequiringSecureCodingError(color, true, null);
    out[k] = data.base64EncodedStringWithOptions(0).js;
  }
  return JSON.stringify(out);
}
"""


def build_terminal_app(out):
    if sys.platform != "darwin":
        print("skipped Terminal.app profile: needs macOS")
        return
    import base64
    named, ansi = terminal_colors()
    slots = {"BackgroundColor": named["Background"], "TextColor": named["Foreground"],
             "TextBoldColor": named["Bold"], "CursorColor": named["Cursor"], "SelectionColor": named["Selection"]}
    for i, name in enumerate(ANSI_NAMES):
        slots[f"ANSI{name}Color"] = ansi[i]
        slots[f"ANSIBright{name}Color"] = ansi[i + 8]
    rgb01 = {k: [x / 255 for x in rgb(v)] for k, v in slots.items()}
    res = subprocess.run(["osascript", "-l", "JavaScript", "-e", JXA_ARCHIVE, json.dumps(rgb01)],
                         capture_output=True, text=True, check=True)
    archived = json.loads(res.stdout)
    profile = {k: base64.b64decode(v) for k, v in archived.items()}
    profile.update({"name": "Amber Signal", "type": "Window Settings", "ProfileCurrentVersion": 2.09,
                    "CursorBlink": False, "CursorType": 0, "UseBoldFonts": True})
    (out / "Amber Signal.terminal").write_bytes(plistlib.dumps(profile, sort_keys=True))


def build_warp(out):
    def block(colors):
        return "\n".join(f"    {n.lower()}: '{c}'" for n, c in zip(ANSI_NAMES, colors))

    write(out / "amber_signal.yaml", "\n".join([
        "name: Amber Signal",
        f"accent: '{b.AMBER}'",
        f"cursor: '{b.AMBER}'",
        f"background: '{b.BLACK}'",
        f"foreground: '{b.VAR}'",
        "details: darker",
        "terminal_colors:",
        "  normal:",
        block(ANSI),
        "  bright:",
        block(ANSI_BRIGHT),
    ]) + "\n")


def build_terminals():
    out = ROOT / "terminal"
    out.mkdir(exist_ok=True)
    build_iterm(out)
    build_terminal_app(out)
    build_warp(out)


# ================================================================ jetbrains
JB_ID = "com.github.tanishhky.ambersignal"
JB_SINCE = "233"


def jb_ui():
    sel = {"selectionBackground": b.AMBER_BAND, "selectionForeground": b.AMBER_TEXT,
           "selectionInactiveBackground": b.AMBER_BAND_DIM, "selectionInactiveForeground": b.AMBER_SOFT,
           "hoverBackground": b.BAND_HI}
    return {
        "*": {"background": b.BLACK, "foreground": b.UI, "infoForeground": b.UI_DIM,
              "disabledForeground": b.UI_FAINT, "borderColor": b.EDGE, "separatorColor": b.EDGE,
              "focusColor": b.AMBER, "focusedBorderColor": b.AMBER, "inactiveBackground": b.BAND,
              "selectionBackground": b.AMBER_BAND, "selectionForeground": b.AMBER_TEXT,
              "selectionInactiveBackground": b.AMBER_BAND_DIM, "selectionBackgroundInactive": b.AMBER_BAND_DIM,
              "hoverBackground": b.BAND_HI, "acceleratorForeground": b.UI_DIM},
        "Component": {"borderColor": b.EDGE, "focusColor": b.AMBER, "focusedBorderColor": b.AMBER,
                      "errorFocusColor": b.ERR, "warningFocusColor": b.WARN},
        "MainToolbar": {"background": b.BLACK, "inactiveBackground": b.BLACK},
        "TitlePane": {"background": b.BLACK, "inactiveBackground": b.BLACK},
        "MainWindow": {"background": b.BLACK},
        "EditorTabs": {"background": b.BAND, "underlinedTabBackground": b.BLACK,
                       "underlinedTabForeground": b.VAR, "underlineColor": b.AMBER,
                       "inactiveUnderlineColor": b.AMBER_GUIDE, "underlineHeight": 2,
                       "hoverBackground": b.BAND_HI, "borderColor": b.EDGE},
        "ToolWindow": {"background": b.BLACK, "Header.background": b.BAND, "Header.inactiveBackground": b.BAND,
                       "Header.borderColor": b.EDGE, "HeaderTab.selectedInactiveBackground": b.BAND_HI,
                       "HeaderTab.hoverBackground": b.BAND_HI, "Button.selectedBackground": b.AMBER_BAND,
                       "Button.selectedForeground": b.AMBER_TEXT},
        "StatusBar": {"background": b.BAND, "borderColor": b.EDGE, "hoverBackground": b.BAND_HI},
        "Tree": {"background": b.BLACK, **sel},
        "List": {"background": b.BLACK, **sel},
        "Table": {"background": b.BLACK, "stripeColor": b.WELL, **sel},
        "Editor": {"background": b.BLACK, "foreground": b.VAR, "shortcutForeground": b.AMBER},
        "EditorPane": {"background": b.BLACK},
        "Panel": {"background": b.BLACK},
        "Popup": {"background": b.WELL, "borderColor": b.EDGE, "Header.activeBackground": b.BAND,
                  "Header.inactiveBackground": b.BAND},
        "PopupMenu": {"background": b.WELL},
        "Menu": {"background": b.WELL},
        "ToolTip": {"background": b.WELL, "borderColor": b.EDGE},
        "Notification": {"background": b.WELL, "borderColor": b.EDGE},
        "TextField": {"background": b.BAND},
        "TextArea": {"background": b.BAND},
        "ComboBox": {"background": b.BAND, "nonEditableBackground": b.BAND},
        "Button": {"startBackground": b.BAND, "endBackground": b.BAND, "startBorderColor": b.EDGE,
                   "endBorderColor": b.EDGE, "default.startBackground": b.AMBER, "default.endBackground": b.AMBER,
                   "default.foreground": b.BLACK, "default.startBorderColor": b.AMBER,
                   "default.endBorderColor": b.AMBER},
        "Link": {"activeForeground": b.AMBER, "hoverForeground": b.AMBER_SOFT, "pressedForeground": b.AMBER_SOFT},
        "ProgressBar": {"progressColor": b.AMBER, "indeterminateStartColor": b.AMBER,
                        "indeterminateEndColor": b.AMBER_GUIDE, "trackColor": b.EDGE},
        "ScrollBar": {"thumbColor": WORD + "99", "hoverThumbColor": WORD_STRONG + "AA",
                      "Mac.thumbColor": WORD + "99", "Mac.hoverThumbColor": WORD_STRONG + "AA",
                      "Transparent.thumbColor": WORD + "99", "Transparent.hoverThumbColor": WORD_STRONG + "AA",
                      "Mac.Transparent.thumbColor": WORD + "99", "Mac.Transparent.hoverThumbColor": WORD_STRONG + "AA"},
        "SearchMatch": {"startBackground": FIND, "endBackground": FIND},
        "Separator": {"separatorColor": b.EDGE},
        "Counter": {"background": b.EDGE_HI, "foreground": b.VAR},
        "TabbedPane": {"underlineColor": b.AMBER, "focusColor": b.BAND_HI, "hoverColor": b.BAND_HI},
    }


def jb_scheme():
    colors = {
        "CARET_COLOR": b.AMBER, "CARET_ROW_COLOR": LINE_HL, "LINE_NUMBERS_COLOR": LINE_NO,
        "LINE_NUMBER_ON_CARET_ROW_COLOR": b.AMBER, "SELECTION_BACKGROUND": b.SEL, "GUTTER_BACKGROUND": b.BLACK,
        "INDENT_GUIDE": GUIDE, "SELECTED_INDENT_GUIDE": GUIDE_ACTIVE, "VISUAL_INDENT_GUIDE": b.EDGE,
        "WHITESPACES": WHITESPACE, "RIGHT_MARGIN_COLOR": b.EDGE, "TEARLINE_COLOR": b.EDGE,
        "METHOD_SEPARATORS_COLOR": b.EDGE, "ADDED_LINES_COLOR": b.ADD, "MODIFIED_LINES_COLOR": b.EDIT,
        "DELETED_LINES_COLOR": b.ERR, "WHITESPACES_MODIFIED_LINES_COLOR": b.EDIT,
        "FILESTATUS_ADDED": b.ADD, "FILESTATUS_MODIFIED": b.EDIT, "FILESTATUS_DELETED": b.ERR,
        "FILESTATUS_UNKNOWN": b.ADD, "FILESTATUS_IGNORED": b.UI_FAINT, "FILESTATUS_MERGED": b.WARN,
        "CONSOLE_BACKGROUND_KEY": b.BLACK, "DOCUMENTATION_COLOR": b.WELL, "LOOKUP_COLOR": b.WELL,
        "NOTIFICATION_BACKGROUND": b.WELL, "SOFT_WRAP_SIGN_COLOR": b.UI_FAINT,
    }

    def att(fg=None, bg=None, font=0, effect=None, effect_type=None):
        return {"FOREGROUND": fg, "BACKGROUND": bg, "FONT_TYPE": font or None,
                "EFFECT_COLOR": effect, "EFFECT_TYPE": effect_type}

    BOLD, ITALIC = 1, 2
    a = {
        "TEXT": att(b.VAR, b.BLACK),
        "DEFAULT_KEYWORD": att(b.AMBER, font=BOLD), "DEFAULT_IDENTIFIER": att(b.VAR),
        "DEFAULT_LOCAL_VARIABLE": att(b.VAR), "DEFAULT_GLOBAL_VARIABLE": att(b.VAR),
        "DEFAULT_CONSTANT": att(b.VAR), "DEFAULT_PARAMETER": att(b.VAR, font=ITALIC),
        "DEFAULT_INSTANCE_FIELD": att(b.PROP), "DEFAULT_STATIC_FIELD": att(b.PROP),
        "DEFAULT_FUNCTION_DECLARATION": att(b.FUNC, font=BOLD), "DEFAULT_FUNCTION_CALL": att(b.FUNC),
        "DEFAULT_INSTANCE_METHOD": att(b.FUNC), "DEFAULT_STATIC_METHOD": att(b.FUNC),
        "DEFAULT_CLASS_NAME": att(b.TYPE), "DEFAULT_CLASS_REFERENCE": att(b.TYPE),
        "DEFAULT_INTERFACE_NAME": att(b.TYPE), "DEFAULT_PREDEFINED_SYMBOL": att(b.FUNC),
        "DEFAULT_STRING": att(b.STR), "DEFAULT_VALID_STRING_ESCAPE": att(b.DECO),
        "DEFAULT_INVALID_STRING_ESCAPE": att(b.ERR), "DEFAULT_NUMBER": att(b.NUM),
        "DEFAULT_LINE_COMMENT": att(b.COM, font=ITALIC), "DEFAULT_BLOCK_COMMENT": att(b.COM, font=ITALIC),
        "DEFAULT_DOC_COMMENT": att(b.DOC, font=ITALIC), "DEFAULT_DOC_COMMENT_TAG": att(b.DOC, font=ITALIC),
        "DEFAULT_METADATA": att(b.DECO), "DEFAULT_OPERATION_SIGN": att(b.PUNCT),
        "DEFAULT_PARENTHS": att(b.PUNCT), "DEFAULT_BRACKETS": att(b.PUNCT), "DEFAULT_BRACES": att(b.PUNCT),
        "DEFAULT_COMMA": att(b.PUNCT), "DEFAULT_DOT": att(b.PUNCT), "DEFAULT_SEMICOLON": att(b.PUNCT),
        "DEFAULT_TAG": att(b.FUNC), "DEFAULT_ATTRIBUTE": att(b.PROP), "DEFAULT_LABEL": att(b.AMBER_SOFT),
        "PY.KEYWORD": att(b.AMBER, font=BOLD), "PY.FUNC_DEFINITION": att(b.FUNC, font=BOLD),
        "PY.CLASS_DEFINITION": att(b.TYPE, font=BOLD), "PY.PARAMETER": att(b.VAR, font=ITALIC),
        "PY.SELF_PARAMETER": att(b.SELF, font=ITALIC), "PY.KEYWORD_ARGUMENT": att(b.VAR, font=ITALIC),
        "PY.BUILTIN_NAME": att(b.FUNC), "PY.PREDEFINED_DEFINITION": att(b.FUNC, font=BOLD),
        "PY.PREDEFINED_USAGE": att(b.PROP), "PY.DECORATOR": att(b.DECO), "PY.ANNOTATION": att(b.TYPE),
        "PY.DOC_COMMENT": att(b.DOC, font=ITALIC), "PY.NUMBER": att(b.NUM),
        "MARKDOWN_HEADER_LEVEL_1": att(b.AMBER, font=BOLD), "MARKDOWN_HEADER_LEVEL_2": att(b.AMBER, font=BOLD),
        "MARKDOWN_HEADER_LEVEL_3": att(b.AMBER, font=BOLD), "MARKDOWN_HEADER_LEVEL_4": att(b.AMBER, font=BOLD),
        "MARKDOWN_HEADER_LEVEL_5": att(b.AMBER, font=BOLD), "MARKDOWN_HEADER_LEVEL_6": att(b.AMBER, font=BOLD),
        "MARKDOWN_BOLD": att(b.VAR, font=BOLD), "MARKDOWN_ITALIC": att(b.VAR, font=ITALIC),
        "MARKDOWN_CODE_SPAN": att(b.NUM), "MARKDOWN_CODE_BLOCK": att(b.NUM),
        "MARKDOWN_LINK_TEXT": att(b.FUNC), "MARKDOWN_LIST_MARKER": att(b.AMBER),
        "MARKDOWN_BLOCK_QUOTE": att(b.DOC, font=ITALIC),
        "ERRORS_ATTRIBUTES": att(effect=b.ERR, effect_type=2), "WARNING_ATTRIBUTES": att(effect=b.WARN, effect_type=2),
        "INFO_ATTRIBUTES": att(effect=b.UI_DIM, effect_type=2), "WRONG_REFERENCES_ATTRIBUTES": att(b.ERR),
        "NOT_USED_ELEMENT_ATTRIBUTES": att(b.UI_DIM), "DEPRECATED_ATTRIBUTES": att(effect=b.WARN, effect_type=3),
        "TYPO": att(effect=b.UI_FAINT, effect_type=2),
        "SEARCH_RESULT_ATTRIBUTES": att(bg=FIND), "TEXT_SEARCH_RESULT_ATTRIBUTES": att(bg=FIND),
        "WRITE_SEARCH_RESULT_ATTRIBUTES": att(bg=WORD_STRONG),
        "IDENTIFIER_UNDER_CARET_ATTRIBUTES": att(bg=WORD),
        "WRITE_IDENTIFIER_UNDER_CARET_ATTRIBUTES": att(bg=WORD_STRONG),
        "MATCHED_BRACE_ATTRIBUTES": att(b.AMBER, b.SEL, font=BOLD),
        "UNMATCHED_BRACE_ATTRIBUTES": att(b.ERR),
        "HYPERLINK_ATTRIBUTES": att(b.AMBER, effect=b.AMBER, effect_type=1),
        "FOLLOWED_HYPERLINK_ATTRIBUTES": att(b.AMBER_SOFT, effect=b.AMBER_SOFT, effect_type=1),
        "FOLDED_TEXT_ATTRIBUTES": att(b.UI_LABEL, b.BAND),
        "CONSOLE_NORMAL_OUTPUT": att(b.VAR), "CONSOLE_ERROR_OUTPUT": att(b.ERR),
        "CONSOLE_USER_INPUT": att(b.ADD), "CONSOLE_SYSTEM_OUTPUT": att(b.UI_LABEL),
    }
    console = ["BLACK", "RED", "GREEN", "YELLOW", "BLUE", "MAGENTA", "CYAN", "GRAY"]
    bright = ["DARKGRAY", "RED_BRIGHT", "GREEN_BRIGHT", "YELLOW_BRIGHT", "BLUE_BRIGHT", "MAGENTA_BRIGHT",
              "CYAN_BRIGHT", "WHITE"]
    for n, c in zip(console, ANSI):
        a[f"CONSOLE_{n}_OUTPUT"] = att(c)
    for n, c in zip(bright, ANSI_BRIGHT):
        a[f"CONSOLE_{n}_OUTPUT"] = att(c)

    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<scheme name="Amber Signal" version="142" parent_scheme="Darcula">',
             "  <metaInfo>", f'    <property name="ide">idea</property>',
             f'    <property name="ideVersion">{JB_SINCE}</property>', "  </metaInfo>", "  <colors>"]
    lines += [f'    <option name="{k}" value="{bare(v)}" />' for k, v in colors.items()]
    lines += ["  </colors>", "  <attributes>"]
    for k, opts in a.items():
        lines.append(f'    <option name="{k}">')
        lines.append("      <value>")
        for key, val in opts.items():
            if val is None:
                continue
            val = bare(val) if isinstance(val, str) else val
            lines.append(f'        <option name="{key}" value="{val}" />')
        lines.append("      </value>")
        lines.append("    </option>")
    lines += ["  </attributes>", "</scheme>"]
    return "\n".join(lines) + "\n"


def jb_plugin_xml():
    desc = ("<p>A black theme in the style of a market data terminal.</p>"
            "<ul><li>Amber marks focus and reserved words, in bold. Nothing else is amber.</li>"
            "<li>Your own names stay quiet: ivory variables, italic parameters, blue functions, teal types.</li>"
            "<li>Strong color means state: violet edited, green new, gold warning, red error.</li></ul>"
            "<p>The same palette as the Amber Signal theme for VS Code and Zed.</p>")
    return "\n".join([
        "<idea-plugin>",
        f"  <id>{JB_ID}</id>",
        "  <name>Amber Signal</name>",
        f"  <version>{VERSION}</version>",
        f'  <vendor url="{REPO}">{escape(AUTHOR)}</vendor>',
        f"  <description><![CDATA[{desc}]]></description>",
        f"  <change-notes><![CDATA[<p>{VERSION}: first release.</p>]]></change-notes>",
        f'  <idea-version since-build="{JB_SINCE}"/>',
        "  <depends>com.intellij.modules.platform</depends>",
        '  <extensions defaultExtensionNs="com.intellij">',
        '    <themeProvider id="amber-signal" path="/themes/amber-signal.theme.json"/>',
        "  </extensions>",
        "</idea-plugin>",
    ]) + "\n"


def plugin_icon_svg():
    bars = [(76, 94, 54, b.AMBER), (140, 94, 68, b.VAR), (96, 134, 64, b.FUNC), (170, 134, 40, b.UI_DIM),
            (96, 174, 44, b.TYPE), (150, 174, 58, b.NUM)]
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 256 256">',
             f'<rect x="4" y="4" width="248" height="248" rx="40" fill="{b.BLACK}" stroke="{b.EDGE}" stroke-width="4"/>',
             f'<path d="M6 66 H250" stroke="{b.EDGE}" stroke-width="3"/>',
             f'<rect x="40" y="24" width="84" height="8" rx="2" fill="{b.AMBER}"/>',
             f'<rect x="140" y="24" width="60" height="8" rx="2" fill="{b.EDGE_HI}"/>',
             f'<rect x="48" y="94" width="10" height="112" rx="3" fill="{b.EDIT}"/>']
    parts += [f'<rect x="{x}" y="{y}" width="{w}" height="18" rx="4" fill="{c}"/>' for x, y, w, c in bars]
    parts += [f'<rect x="76" y="214" width="40" height="10" rx="3" fill="{b.ADD}"/>', "</svg>"]
    return "\n".join(parts) + "\n"


def build_jetbrains():
    res = ROOT / "jetbrains" / "resources"
    write(res / "META-INF" / "plugin.xml", jb_plugin_xml())
    write(res / "META-INF" / "pluginIcon.svg", plugin_icon_svg())
    theme = {"name": "Amber Signal", "dark": True, "author": AUTHOR,
             "editorScheme": "/themes/amber-signal.xml", "ui": jb_ui()}
    write(res / "themes" / "amber-signal.theme.json", json.dumps(theme, indent=2) + "\n")
    write(res / "themes" / "amber-signal.xml", jb_scheme())
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    jar = dist / f"amber-signal-jetbrains-{VERSION}.jar"
    with zipfile.ZipFile(jar, "w", zipfile.ZIP_DEFLATED) as z:
        manifest = zipfile.ZipInfo("META-INF/MANIFEST.MF", date_time=(2026, 1, 1, 0, 0, 0))
        z.writestr(manifest, "Manifest-Version: 1.0\r\n\r\n")
        for path in sorted(res.rglob("*")):
            if path.is_file():
                info = zipfile.ZipInfo(path.relative_to(res).as_posix(), date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, path.read_bytes())
    return jar


def main():
    build_zed()
    build_terminals()
    jar = build_jetbrains()
    print(f"ports {VERSION}: zed/, terminal/, jetbrains/ and {jar.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
