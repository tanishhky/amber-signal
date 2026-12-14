"""Generate the Amber Signal color theme and file icon theme.

Design rules:
  * Pure black canvas with midnight-blue header bands and a visible edge on
    every panel, in the spirit of financial market terminals.
  * Amber has exactly two jobs: where your focus is (selection, active tab,
    active indent guide, cursor, current line number) and reserved words
    (amber bold). Nothing else in the editor is amber.
  * Names you write stay quiet: ivory variables, italic parameters, blue
    functions, teal types, slate attributes.
  * Strong color otherwise only marks state: violet edited, green new,
    gold warning, red error.
  * File types get two-letter mnemonic chips; common project folders get a
    color.

Run `python3 scripts/build.py` to rewrite themes/ and icons/ from the
constants below, then `npx @vscode/vsce package` to build the .vsix.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ================================================================ palette
BLACK = "#000000"
BAND = "#070B16"       # midnight header bands (tabs strip, section headers, status)
BAND_HI = "#0E1528"    # hover on bands and lists
WELL = "#05070E"       # widgets, menus, quick input
EDGE = "#1E2740"       # every boundary
EDGE_HI = "#2C3A5C"

AMBER = "#FB8B1E"      # focus and reserved words
AMBER_SOFT = "#FFB65C"
AMBER_TEXT = "#FFD29A"
AMBER_BAND = "#3A2302"   # focused selection
AMBER_BAND_DIM = "#241601"  # selection while focus is elsewhere
AMBER_GUIDE = "#9A5A12"

UI = "#C3C8D6"         # explorer names, ordinary UI text
UI_DIM = "#6E7896"
UI_FAINT = "#4A5168"
UI_LABEL = "#8A93AD"

VAR = "#ECE8DF"        # variables: the names you write
PROP = "#A3ACC2"       # attributes and properties
NS = "#8F98AE"         # modules (np, pd)
FUNC = "#8FB2F0"       # functions and methods
TYPE = "#7CC4CF"       # classes and types
STR = "#B5AC8F"
NUM = "#E9D98B"
COM = "#5B6378"
DOC = "#6B7389"
PUNCT = "#7D869C"
DECO = "#D9A35B"
SELF = "#A3ACC2"

EDIT = "#A08CFF"       # state: edited
ADD = "#5FD38D"        # state: new
WARN = "#E2BE6A"       # state: warning
ERR = "#FF4D5E"        # state: error
INFO = "#8FB2F0"

SEL = "#1F2F5C"        # text selection in the editor
SEL_DIM = "#16203D"


def a(hex_color, alpha):
    return hex_color + alpha


COLORS = {
    # base
    "foreground": UI, "descriptionForeground": UI_DIM, "disabledForeground": UI_FAINT,
    "errorForeground": ERR, "focusBorder": AMBER, "contrastBorder": "#00000000",
    "icon.foreground": UI_LABEL, "widget.shadow": "#00000099", "selection.background": SEL,
    "sash.hoverBorder": AMBER, "textLink.foreground": AMBER, "textLink.activeForeground": AMBER_SOFT,
    "textPreformat.foreground": NUM, "textBlockQuote.background": WELL, "textBlockQuote.border": EDGE,
    "textCodeBlock.background": WELL, "textSeparator.foreground": EDGE,
    # window
    "titleBar.activeBackground": BLACK, "titleBar.activeForeground": UI_LABEL,
    "titleBar.inactiveBackground": BLACK, "titleBar.inactiveForeground": UI_FAINT, "titleBar.border": EDGE,
    "commandCenter.background": BAND, "commandCenter.foreground": UI_LABEL,
    "commandCenter.activeBackground": BAND_HI, "commandCenter.activeForeground": AMBER_TEXT,
    "commandCenter.border": EDGE, "commandCenter.activeBorder": AMBER,
    "window.activeBorder": EDGE, "window.inactiveBorder": EDGE,
    # activity bar
    "activityBar.background": BLACK, "activityBar.foreground": AMBER, "activityBar.inactiveForeground": UI_FAINT,
    "activityBar.activeBorder": AMBER, "activityBar.activeBackground": BAND, "activityBar.border": EDGE,
    "activityBar.activeFocusBorder": AMBER, "activityBarBadge.background": EDIT, "activityBarBadge.foreground": BLACK,
    "activityBarTop.foreground": AMBER, "activityBarTop.inactiveForeground": UI_FAINT,
    "activityBarTop.activeBorder": AMBER,
    # side bar
    "sideBar.background": BLACK, "sideBar.foreground": UI, "sideBar.border": EDGE,
    "sideBarTitle.foreground": UI_LABEL, "sideBarSectionHeader.background": BAND,
    "sideBarSectionHeader.foreground": UI_LABEL, "sideBarSectionHeader.border": EDGE,
    "sideBarStickyScroll.background": BAND, "sideBarStickyScroll.border": EDGE,
    "sideBarStickyScroll.shadow": "#000000", "sideBar.dropBackground": a(AMBER, "22"),
    # lists and trees: focus must be obvious
    "list.activeSelectionBackground": AMBER_BAND, "list.activeSelectionForeground": AMBER_TEXT,
    "list.activeSelectionIconForeground": AMBER_TEXT,
    "list.inactiveSelectionBackground": AMBER_BAND_DIM, "list.inactiveSelectionForeground": AMBER_SOFT,
    "list.inactiveSelectionIconForeground": AMBER_SOFT,
    "list.focusOutline": AMBER, "list.focusAndSelectionOutline": AMBER, "list.inactiveFocusOutline": AMBER_GUIDE,
    "list.focusBackground": AMBER_BAND, "list.focusForeground": AMBER_TEXT,
    "list.inactiveFocusBackground": AMBER_BAND_DIM,
    "list.hoverBackground": BAND_HI, "list.hoverForeground": VAR, "list.highlightForeground": AMBER,
    "list.focusHighlightForeground": AMBER_SOFT, "list.errorForeground": ERR, "list.warningForeground": WARN,
    "list.invalidItemForeground": ERR, "list.deemphasizedForeground": UI_FAINT, "list.dropBackground": a(AMBER, "22"),
    "listFilterWidget.background": WELL, "listFilterWidget.outline": AMBER, "listFilterWidget.noMatchesOutline": ERR,
    "tree.indentGuidesStroke": AMBER_GUIDE, "tree.inactiveIndentGuidesStroke": EDGE, "tree.tableColumnsBorder": EDGE,
    # editor groups and tabs
    "editorGroup.border": EDGE, "editorGroup.dropBackground": a(AMBER, "18"),
    "editorGroupHeader.tabsBackground": BAND, "editorGroupHeader.tabsBorder": EDGE,
    "editorGroupHeader.noTabsBackground": BAND, "editorGroupHeader.border": EDGE,
    "tab.activeBackground": BLACK, "tab.activeForeground": VAR, "tab.activeBorderTop": AMBER,
    "tab.activeBorder": BLACK, "tab.unfocusedActiveBackground": BLACK, "tab.unfocusedActiveForeground": UI,
    "tab.unfocusedActiveBorderTop": AMBER_GUIDE, "tab.unfocusedActiveBorder": BLACK,
    "tab.inactiveBackground": BAND, "tab.inactiveForeground": UI_DIM, "tab.unfocusedInactiveForeground": UI_FAINT,
    "tab.border": EDGE, "tab.hoverBackground": BAND_HI, "tab.hoverForeground": VAR,
    "tab.unfocusedHoverBackground": BAND_HI, "tab.lastPinnedBorder": EDGE_HI,
    "tab.activeModifiedBorder": EDIT, "tab.inactiveModifiedBorder": a(EDIT, "80"),
    "tab.dragAndDropBorder": AMBER,
    "breadcrumb.background": BLACK, "breadcrumb.foreground": UI_DIM, "breadcrumb.focusForeground": AMBER_SOFT,
    "breadcrumb.activeSelectionForeground": AMBER, "breadcrumbPicker.background": WELL,
    # editor
    "editor.background": BLACK, "editor.foreground": VAR,
    "editorLineNumber.foreground": "#353C50", "editorLineNumber.activeForeground": AMBER,
    "editorLineNumber.dimmedForeground": "#262B3A",
    "editorCursor.foreground": AMBER, "editorCursor.background": BLACK,
    "editor.lineHighlightBackground": "#0A0E18", "editor.lineHighlightBorder": "#00000000",
    "editor.selectionBackground": SEL, "editor.inactiveSelectionBackground": SEL_DIM,
    "editor.selectionHighlightBackground": a(SEL, "99"), "editor.wordHighlightBackground": "#1B244099",
    "editor.wordHighlightStrongBackground": "#2A365A99", "editor.findMatchBackground": "#5A3A00",
    "editor.findMatchBorder": AMBER, "editor.findMatchHighlightBackground": "#3A270099",
    "editor.findRangeHighlightBackground": "#1B244066", "editor.rangeHighlightBackground": "#1B244066",
    "editor.hoverHighlightBackground": "#1B244066", "editor.foldBackground": "#0E152866",
    "editorLink.activeForeground": AMBER,
    "editorWhitespace.foreground": "#1C2030", "editorRuler.foreground": EDGE,
    "editorIndentGuide.background1": "#151A28", "editorIndentGuide.activeBackground1": "#3A4560",
    "editorBracketMatch.background": a(SEL, "AA"), "editorBracketMatch.border": a(AMBER, "AA"),
    "editorBracketHighlight.foreground1": "#9AA3BA", "editorBracketHighlight.foreground2": "#C9B98F",
    "editorBracketHighlight.foreground3": "#8FB2F0", "editorBracketHighlight.foreground4": "#9AA3BA",
    "editorBracketHighlight.foreground5": "#C9B98F", "editorBracketHighlight.foreground6": "#8FB2F0",
    "editorBracketHighlight.unexpectedBracket.foreground": ERR,
    "editorCodeLens.foreground": UI_FAINT, "editorInlayHint.foreground": UI_DIM,
    "editorInlayHint.background": "#0A0E18", "editorGhostText.foreground": "#4A5168",
    "editorUnnecessaryCode.opacity": "#00000088",
    "editorError.foreground": ERR, "editorWarning.foreground": WARN, "editorInfo.foreground": INFO,
    "editorHint.foreground": UI_DIM,
    "editorGutter.background": BLACK, "editorGutter.modifiedBackground": EDIT,
    "editorGutter.addedBackground": ADD, "editorGutter.deletedBackground": ERR,
    "editorGutter.foldingControlForeground": UI_DIM,
    "editorOverviewRuler.border": EDGE, "editorOverviewRuler.modifiedForeground": EDIT,
    "editorOverviewRuler.addedForeground": ADD, "editorOverviewRuler.deletedForeground": ERR,
    "editorOverviewRuler.errorForeground": ERR, "editorOverviewRuler.warningForeground": WARN,
    "editorOverviewRuler.infoForeground": INFO, "editorOverviewRuler.findMatchForeground": AMBER,
    "editorOverviewRuler.selectionHighlightForeground": "#3A4870",
    "editorStickyScroll.background": BLACK, "editorStickyScroll.border": EDGE,
    "editorStickyScroll.shadow": "#000000", "editorStickyScrollHover.background": BAND_HI,
    # widgets
    "editorWidget.background": WELL, "editorWidget.foreground": UI, "editorWidget.border": EDGE,
    "editorSuggestWidget.background": WELL, "editorSuggestWidget.border": EDGE,
    "editorSuggestWidget.foreground": UI, "editorSuggestWidget.selectedBackground": AMBER_BAND,
    "editorSuggestWidget.selectedForeground": AMBER_TEXT, "editorSuggestWidget.highlightForeground": AMBER,
    "editorSuggestWidget.focusHighlightForeground": AMBER_SOFT,
    "editorHoverWidget.background": WELL, "editorHoverWidget.border": EDGE,
    "editorHoverWidget.statusBarBackground": BAND,
    "debugExceptionWidget.background": WELL, "debugExceptionWidget.border": ERR,
    "editorMarkerNavigation.background": WELL, "editorMarkerNavigationError.background": ERR,
    "editorMarkerNavigationWarning.background": WARN,
    "peekView.border": AMBER, "peekViewEditor.background": WELL, "peekViewResult.background": BLACK,
    "peekViewTitle.background": BAND, "peekViewTitleLabel.foreground": AMBER, "peekViewTitleDescription.foreground": UI_DIM,
    "peekViewResult.selectionBackground": AMBER_BAND, "peekViewResult.selectionForeground": AMBER_TEXT,
    "peekViewEditor.matchHighlightBackground": "#5A3A0099", "peekViewResult.matchHighlightBackground": "#5A3A0099",
    # diff
    "diffEditor.insertedTextBackground": a(ADD, "22"), "diffEditor.removedTextBackground": a(ERR, "22"),
    "diffEditor.insertedLineBackground": a(ADD, "12"), "diffEditor.removedLineBackground": a(ERR, "12"),
    "diffEditor.border": EDGE, "diffEditor.diagonalFill": "#1E274066",
    "diffEditorGutter.insertedLineBackground": a(ADD, "30"), "diffEditorGutter.removedLineBackground": a(ERR, "30"),
    "merge.currentHeaderBackground": a(ADD, "40"), "merge.incomingHeaderBackground": a(FUNC, "40"),
    # panel and terminal
    "panel.background": BLACK, "panel.border": EDGE, "panel.dropBorder": AMBER,
    "panelTitle.activeForeground": AMBER, "panelTitle.activeBorder": AMBER,
    "panelTitle.inactiveForeground": UI_DIM, "panelSectionHeader.background": BAND,
    "panelSectionHeader.foreground": UI_LABEL, "panelSectionHeader.border": EDGE,
    "panelSection.border": EDGE, "panelInput.border": EDGE,
    "panelStickyScroll.background": BAND, "panelStickyScroll.border": EDGE,
    "outputView.background": BLACK, "outputViewStickyScroll.background": BAND,
    "terminal.background": BLACK, "terminal.foreground": VAR, "terminal.border": EDGE,
    "terminalCursor.foreground": AMBER, "terminalCursor.background": BLACK,
    "terminal.selectionBackground": SEL, "terminal.inactiveSelectionBackground": SEL_DIM,
    "terminal.findMatchBackground": "#5A3A00", "terminal.findMatchHighlightBackground": "#3A270099",
    "terminal.tab.activeBorder": AMBER, "terminalCommandDecoration.defaultBackground": UI_FAINT,
    "terminalCommandDecoration.successBackground": ADD, "terminalCommandDecoration.errorBackground": ERR,
    "terminal.ansiBlack": "#000000", "terminal.ansiRed": ERR, "terminal.ansiGreen": ADD,
    "terminal.ansiYellow": AMBER, "terminal.ansiBlue": "#6E9BFF", "terminal.ansiMagenta": EDIT,
    "terminal.ansiCyan": TYPE, "terminal.ansiWhite": "#C9CCD6",
    "terminal.ansiBrightBlack": "#4A5168", "terminal.ansiBrightRed": "#FF7A86",
    "terminal.ansiBrightGreen": "#8BE6AE", "terminal.ansiBrightYellow": AMBER_SOFT,
    "terminal.ansiBrightBlue": "#9DBBFF", "terminal.ansiBrightMagenta": "#C2B5FF",
    "terminal.ansiBrightCyan": "#A6E3EA", "terminal.ansiBrightWhite": "#FFFFFF",
    # status bar
    "statusBar.background": BAND, "statusBar.foreground": UI_LABEL, "statusBar.border": EDGE,
    "statusBar.focusBorder": AMBER, "statusBar.noFolderBackground": BAND, "statusBar.noFolderForeground": UI_LABEL,
    "statusBar.debuggingBackground": AMBER_BAND, "statusBar.debuggingForeground": AMBER_TEXT,
    "statusBar.debuggingBorder": AMBER,
    "statusBarItem.hoverBackground": BAND_HI, "statusBarItem.hoverForeground": VAR,
    "statusBarItem.activeBackground": EDGE_HI, "statusBarItem.focusBorder": AMBER,
    "statusBarItem.remoteBackground": AMBER, "statusBarItem.remoteForeground": BLACK,
    "statusBarItem.remoteHoverBackground": AMBER_SOFT, "statusBarItem.remoteHoverForeground": BLACK,
    "statusBarItem.prominentBackground": EDGE_HI, "statusBarItem.prominentForeground": VAR,
    "statusBarItem.errorBackground": "#4A0D16", "statusBarItem.errorForeground": "#FFC2C8",
    "statusBarItem.warningBackground": "#3A2C08", "statusBarItem.warningForeground": "#F6E2AE",
    # inputs, buttons, menus
    "input.background": BAND, "input.foreground": VAR, "input.border": EDGE, "input.placeholderForeground": UI_FAINT,
    "inputOption.activeBorder": AMBER, "inputOption.activeBackground": AMBER_BAND, "inputOption.activeForeground": AMBER_TEXT,
    "inputValidation.errorBackground": "#2A0710", "inputValidation.errorBorder": ERR,
    "inputValidation.warningBackground": "#241B05", "inputValidation.warningBorder": WARN,
    "inputValidation.infoBackground": WELL, "inputValidation.infoBorder": INFO,
    "dropdown.background": BAND, "dropdown.border": EDGE, "dropdown.foreground": UI, "dropdown.listBackground": WELL,
    "checkbox.background": BAND, "checkbox.border": EDGE_HI, "checkbox.foreground": AMBER,
    "button.background": AMBER, "button.foreground": BLACK, "button.hoverBackground": AMBER_SOFT,
    "button.border": "#00000000", "button.separator": a(BLACK, "66"),
    "button.secondaryBackground": BAND_HI, "button.secondaryForeground": UI, "button.secondaryHoverBackground": EDGE_HI,
    "badge.background": EDGE_HI, "badge.foreground": AMBER_TEXT,
    "progressBar.background": AMBER, "scrollbar.shadow": "#000000",
    "scrollbarSlider.background": "#1B244099", "scrollbarSlider.hoverBackground": "#2A365AAA",
    "scrollbarSlider.activeBackground": "#3A4870CC",
    "menu.background": WELL, "menu.foreground": UI, "menu.border": EDGE, "menu.separatorBackground": EDGE,
    "menu.selectionBackground": AMBER_BAND, "menu.selectionForeground": AMBER_TEXT, "menu.selectionBorder": AMBER,
    "menubar.selectionBackground": BAND_HI, "menubar.selectionForeground": VAR,
    "quickInput.background": WELL, "quickInput.foreground": UI, "quickInputTitle.background": BAND,
    "quickInputList.focusBackground": AMBER_BAND, "quickInputList.focusForeground": AMBER_TEXT,
    "quickInputList.focusIconForeground": AMBER_TEXT,
    "pickerGroup.foreground": AMBER, "pickerGroup.border": EDGE,
    "keybindingLabel.background": BAND, "keybindingLabel.foreground": AMBER_TEXT,
    "keybindingLabel.border": EDGE_HI, "keybindingLabel.bottomBorder": EDGE,
    "notifications.background": WELL, "notifications.foreground": UI, "notifications.border": EDGE,
    "notificationCenter.border": EDGE, "notificationCenterHeader.background": BAND,
    "notificationCenterHeader.foreground": UI_LABEL, "notificationToast.border": EDGE,
    "notificationLink.foreground": AMBER, "notificationsErrorIcon.foreground": ERR,
    "notificationsWarningIcon.foreground": WARN, "notificationsInfoIcon.foreground": INFO,
    "problemsErrorIcon.foreground": ERR, "problemsWarningIcon.foreground": WARN, "problemsInfoIcon.foreground": INFO,
    # git decorations (state)
    "gitDecoration.modifiedResourceForeground": EDIT, "gitDecoration.stageModifiedResourceForeground": EDIT,
    "gitDecoration.addedResourceForeground": ADD, "gitDecoration.untrackedResourceForeground": ADD,
    "gitDecoration.deletedResourceForeground": ERR, "gitDecoration.stageDeletedResourceForeground": ERR,
    "gitDecoration.conflictingResourceForeground": ERR, "gitDecoration.renamedResourceForeground": ADD,
    "gitDecoration.ignoredResourceForeground": UI_FAINT, "gitDecoration.submoduleResourceForeground": FUNC,
    "scmGraph.historyItemRefColor": AMBER, "scmGraph.historyItemHoverLabelForeground": BLACK,
    # notebooks: the focused cell must be obvious
    "notebook.cellBorderColor": EDGE, "notebook.focusedCellBorder": AMBER, "notebook.focusedEditorBorder": AMBER,
    "notebook.inactiveFocusedCellBorder": AMBER_GUIDE, "notebook.selectedCellBorder": EDGE_HI,
    "notebook.selectedCellBackground": "#0A0E18", "notebook.focusedCellBackground": "#05070E",
    "notebook.cellEditorBackground": WELL, "notebook.editorBackground": BLACK,
    "notebook.outputContainerBackgroundColor": BLACK, "notebook.outputContainerBorderColor": EDGE,
    "notebook.cellToolbarSeparator": EDGE, "notebook.cellStatusBarItemHoverBackground": BAND_HI,
    "notebookStatusSuccessIcon.foreground": ADD, "notebookStatusErrorIcon.foreground": ERR,
    "notebookStatusRunningIcon.foreground": AMBER,
    # settings, welcome, misc
    "settings.headerForeground": AMBER, "settings.modifiedItemIndicator": EDIT,
    "settings.focusedRowBackground": "#0A0E18", "settings.focusedRowBorder": AMBER_GUIDE,
    "settings.rowHoverBackground": "#0A0E18", "settings.headerBorder": EDGE, "settings.sashBorder": EDGE,
    "welcomePage.background": BLACK, "welcomePage.tileBackground": WELL, "welcomePage.tileBorder": EDGE,
    "walkThrough.embeddedEditorBackground": WELL,
    "extensionButton.prominentBackground": AMBER, "extensionButton.prominentForeground": BLACK,
    "extensionButton.prominentHoverBackground": AMBER_SOFT, "extensionBadge.remoteBackground": AMBER,
    "extensionIcon.starForeground": AMBER, "extensionIcon.verifiedForeground": FUNC,
    "debugToolBar.background": WELL, "debugToolBar.border": EDGE,
    "debugIcon.breakpointForeground": ERR, "editor.stackFrameHighlightBackground": "#3A230255",
    "editor.focusedStackFrameHighlightBackground": "#3A230288",
    "minimap.background": BLACK, "minimap.selectionHighlight": SEL,
    "minimapGutter.modifiedBackground": EDIT, "minimapGutter.addedBackground": ADD,
    "minimapGutter.deletedBackground": ERR,
    "chat.requestBackground": WELL, "chat.requestBorder": EDGE, "chat.slashCommandForeground": AMBER,
    "chat.avatarBackground": BAND, "chat.avatarForeground": AMBER,
}

KEYWORD = {"foreground": AMBER, "fontStyle": "bold"}

TOKENS = [
    ("Comments", ["comment", "punctuation.definition.comment"], {"foreground": COM, "fontStyle": "italic"}),
    ("Docstrings", ["string.quoted.docstring", "string.quoted.docstring.multi.python",
                    "string.quoted.docstring.raw.multi.python", "string.quoted.docstring.single.python"],
     {"foreground": DOC, "fontStyle": "italic"}),
    ("Strings", ["string", "string.quoted", "string.template", "storage.type.string.python"], {"foreground": STR}),
    ("String escapes and format", ["constant.character.escape", "constant.other.placeholder", "storage.type.format",
                                   "meta.format.percent", "meta.format.brace", "punctuation.definition.template-expression"],
     {"foreground": DECO}),
    ("Numbers", ["constant.numeric", "storage.type.imaginary.number.python", "storage.type.number.python"],
     {"foreground": NUM}),
    # reserved words: amber bold, the only bold text in code besides definitions
    ("Reserved words", ["keyword", "keyword.control", "keyword.other", "storage.type", "storage.modifier",
                        "keyword.operator.logical.python", "keyword.operator.word", "keyword.operator.new",
                        "keyword.operator.expression", "keyword.operator.sizeof", "keyword.operator.instanceof",
                        "keyword.operator.typeof", "keyword.operator.delete", "keyword.operator.in",
                        "constant.language", "variable.language.this", "variable.language.super",
                        "storage.type.function.python", "storage.type.class.python",
                        "storage.type.function.lambda.python", "storage.type.function.async.python",
                        "keyword.control.import.python", "keyword.control.flow.python",
                        "support.function.be.latex", "keyword.control.preamble.latex", "storage.type.function.latex",
                        "keyword.control.include.latex", "keyword.control.cite.latex", "keyword.control.ref.latex",
                        "keyword.control.label.latex", "support.function.section.latex"], KEYWORD),
    ("Operators and punctuation", ["keyword.operator", "punctuation", "meta.brace", "punctuation.separator",
                                   "punctuation.section", "punctuation.definition.parameters",
                                   "punctuation.definition.arguments", "punctuation.definition.list"],
     {"foreground": PUNCT}),
    ("Variables", ["variable", "variable.other", "variable.other.readwrite", "meta.function-call.arguments",
                   "meta.definition.variable", "entity.name.variable"], {"foreground": VAR}),
    ("Parameters", ["variable.parameter", "variable.parameter.function.language.python", "meta.function.parameters"],
     {"foreground": VAR, "fontStyle": "italic"}),
    ("self and cls", ["variable.language.special.self.python", "variable.parameter.function.language.special.self.python",
                      "variable.language.special.cls.python", "variable.parameter.function.language.special.cls.python"],
     {"foreground": SELF, "fontStyle": "italic"}),
    ("Attributes", ["meta.attribute.python", "variable.other.property", "variable.other.object.property",
                    "variable.other.member", "entity.other.attribute-name", "support.type.property-name",
                    "support.type.property-name.json", "support.type.property-name.toml", "entity.name.tag.yaml"],
     {"foreground": PROP}),
    ("Modules", ["entity.name.namespace", "entity.name.module", "support.other.namespace"], {"foreground": NS}),
    ("Functions", ["entity.name.function", "meta.function-call.generic", "support.function", "support.function.builtin",
                   "support.function.magic.python", "variable.function", "support.function.general.tex"],
     {"foreground": FUNC}),
    ("Function definitions", ["meta.function.python entity.name.function", "entity.name.function.definition"],
     {"foreground": FUNC, "fontStyle": "bold"}),
    ("Classes and types", ["entity.name.type", "entity.name.class", "support.class", "support.type",
                           "support.type.python", "entity.other.inherited-class", "storage.type.annotation",
                           "meta.indexed-name.python support.type"], {"foreground": TYPE}),
    ("Class definitions", ["meta.class.python entity.name.type.class"],
     {"foreground": TYPE, "fontStyle": "bold"}),
    ("Decorators", ["entity.name.function.decorator", "meta.function.decorator", "punctuation.definition.decorator",
                    "meta.decorator"], {"foreground": DECO}),
    ("Tags", ["entity.name.tag", "punctuation.definition.tag"], {"foreground": FUNC}),
    ("Markdown headings", ["markup.heading", "entity.name.section.markdown", "markup.heading.setext",
                           "punctuation.definition.heading.markdown"], {"foreground": AMBER, "fontStyle": "bold"}),
    ("Markdown bold", ["markup.bold"], {"foreground": VAR, "fontStyle": "bold"}),
    ("Markdown italic", ["markup.italic"], {"foreground": VAR, "fontStyle": "italic"}),
    ("Markdown code", ["markup.inline.raw", "markup.fenced_code.block", "markup.raw"], {"foreground": NUM}),
    ("Markdown links", ["markup.underline.link", "string.other.link"], {"foreground": FUNC}),
    ("Markdown quotes", ["markup.quote"], {"foreground": DOC, "fontStyle": "italic"}),
    ("Markdown lists", ["punctuation.definition.list.begin.markdown", "beginning.punctuation.definition.list.markdown"],
     {"foreground": AMBER}),
    ("LaTeX math", ["string.other.math", "meta.math.block", "support.class.math"], {"foreground": NUM}),
    ("Invalid", ["invalid", "invalid.illegal"], {"foreground": ERR}),
    ("Deprecated", ["invalid.deprecated"], {"foreground": WARN, "fontStyle": "strikethrough"}),
]

def plain(color, italic=False, bold=False):
    # explicit styles: unset bits would otherwise inherit bold from mapped TextMate scopes
    return {"foreground": color, "bold": bold, "italic": italic}


SEMANTIC = {
    "variable": plain(VAR),
    "variable.declaration": plain(VAR),
    "parameter": plain(VAR, italic=True),
    "selfParameter": plain(SELF, italic=True),
    "clsParameter": plain(SELF, italic=True),
    "property": plain(PROP),
    "namespace": plain(NS),
    "function": plain(FUNC),
    "method": plain(FUNC),
    "function.declaration": plain(FUNC, bold=True),
    "method.declaration": plain(FUNC, bold=True),
    "class": plain(TYPE),
    "class.declaration": plain(TYPE, bold=True),
    "type": plain(TYPE),
    "typeParameter": plain(TYPE, italic=True),
    "enum": plain(TYPE),
    "enumMember": plain(NUM),
    "decorator": plain(DECO),
}

# ================================================================ icons
# Mnemonic chips: filled block, two-letter code in black.
CHIP = {
    "py": ("PY", "#4C8DFF"), "nb": ("NB", "#FF7A33"), "md": ("MD", "#D9D3C3"), "tex": ("TX", "#4FCB86"),
    "bib": ("BB", "#3B9C66"), "pdf": ("PD", "#E8484C"), "data": ("DT", "#35C2C9"), "csv": ("CV", "#35C2C9"),
    "xls": ("XL", "#2FA36B"), "json": ("{}", "#F2C94C"), "cfg": ("CF", "#8C9BB8"), "yml": ("YM", "#8C9BB8"),
    "toml": ("TM", "#8C9BB8"), "env": ("EV", "#8C9BB8"), "html": ("HT", "#F06A35"), "css": ("CS", "#5C7CFF"),
    "js": ("JS", "#F0DB4F"), "ts": ("TS", "#3178C6"), "sh": ("SH", "#8BD46E"), "img": ("IM", "#D98AA3"),
    "doc": ("DC", "#3F7FD6"), "ppt": ("PP", "#E0703A"), "r": ("R", "#4C8DFF"), "sql": ("SQ", "#E08A4C"),
    "git": ("GT", "#6E7896"), "lock": ("LK", "#6E7896"), "log": ("LG", "#6E7896"), "lic": ("LI", "#6E7896"),
    "docker": ("DK", "#2496ED"), "c": ("C", "#7E9BD8"), "cpp": ("C+", "#7E9BD8"), "java": ("JV", "#E0703A"),
    "rs": ("RS", "#DE8F6E"), "go": ("GO", "#4FC3D9"), "zip": ("ZP", "#8C9BB8"), "vid": ("VD", "#D98AA3"),
}

EXT = {
    "py": "py", "pyi": "py", "pyx": "py", "ipynb": "nb", "md": "md", "markdown": "md", "mdx": "md",
    "tex": "tex", "sty": "tex", "cls": "tex", "bib": "bib", "pdf": "pdf",
    "csv": "csv", "tsv": "csv", "parquet": "data", "feather": "data", "h5": "data", "hdf5": "data",
    "pkl": "data", "pickle": "data", "npy": "data", "npz": "data", "db": "data", "sqlite": "data", "arrow": "data",
    "xlsx": "xls", "xls": "xls", "xlsm": "xls", "json": "json", "jsonl": "json", "geojson": "json",
    "yaml": "yml", "yml": "yml", "toml": "toml", "ini": "cfg", "cfg": "cfg", "conf": "cfg", "plist": "cfg",
    "env": "env", "html": "html", "htm": "html", "css": "css", "scss": "css", "js": "js", "mjs": "js", "cjs": "js",
    "jsx": "js", "ts": "ts", "tsx": "ts", "sh": "sh", "zsh": "sh", "bash": "sh", "fish": "sh",
    "png": "img", "jpg": "img", "jpeg": "img", "gif": "img", "svg": "img", "webp": "img", "heic": "img", "ico": "img",
    "docx": "doc", "doc": "doc", "pptx": "ppt", "r": "r", "rmd": "r", "sql": "sql", "lock": "lock", "log": "log",
    "c": "c", "h": "c", "cpp": "cpp", "hpp": "cpp", "cc": "cpp", "java": "java", "rs": "rs", "go": "go",
    "zip": "zip", "gz": "zip", "tar": "zip", "mp4": "vid", "mov": "vid",
}

NAMES = {
    "pyproject.toml": "cfg", "requirements.txt": "cfg", "setup.cfg": "cfg", "setup.py": "py", "makefile": "sh",
    ".gitignore": "git", ".gitattributes": "git", ".gitmodules": "git", "license": "lic", "license.md": "lic",
    "dockerfile": "docker", ".env": "env", ".env.local": "env", "package.json": "json", "uv.lock": "lock",
    "poetry.lock": "lock", "package-lock.json": "lock", ".ds_store": "git",
}

# Folders: one shape, with a color for common project folders.
FOLDER_KINDS = {
    "src": "#4C8DFF", "lib": "#4C8DFF", "app": "#4C8DFF",
    "tests": "#5FD38D", "test": "#5FD38D",
    "notebooks": "#FF7A33", "notebook": "#FF7A33",
    "data": "#35C2C9", "datasets": "#35C2C9", "raw": "#35C2C9", "processed": "#35C2C9",
    "docs": "#D9D3C3", "doc": "#D9D3C3", "paper": "#D9D3C3", "papers": "#D9D3C3", "report": "#D9D3C3",
    "scripts": "#8BD46E", "bin": "#8BD46E",
    "config": "#8C9BB8", "configs": "#8C9BB8", ".github": "#8C9BB8", ".vscode": "#8C9BB8",
    "figures": "#D98AA3", "plots": "#D98AA3", "assets": "#D98AA3", "images": "#D98AA3",
    "results": "#E9D98B", "output": "#E9D98B", "outputs": "#E9D98B",
}
FOLDER_PLAIN = "#8A93AD"


def chip_svg(code, color):
    size = 7.6 if len(code) == 2 else 8.6
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16">'
            f'<rect x="0.5" y="2.5" width="15" height="11" rx="1.6" fill="{color}"/>'
            f'<text x="8" y="10.75" text-anchor="middle" font-family="Menlo, monospace" font-weight="700" '
            f'font-size="{size}" letter-spacing="-0.3" fill="#000">{code.replace("&", "&amp;")}</text></svg>')


def plain_file_svg():
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16">'
            '<rect x="0.5" y="2.5" width="15" height="11" rx="1.6" fill="none" stroke="#6E7896"/>'
            '<path d="M4 6.5h8M4 9.5h5" stroke="#6E7896" stroke-width="1.2"/></svg>')


def folder_svg(color, is_open):
    if is_open:
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16">'
                f'<path d="M1 4h5l1.5 1.5H15v1.5H4.2L1 13z" fill="{color}" opacity="0.35"/>'
                f'<path d="M1 13V4h5l1.5 1.5H14V7" fill="none" stroke="{color}" stroke-width="1.2" stroke-linejoin="round"/>'
                f'<path d="M1 13l2.6-6h12L13 13z" fill="{color}" opacity="0.85"/></svg>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16">'
            f'<path d="M1 13V3.5h5l1.5 1.5H15V13z" fill="{color}" opacity="0.22"/>'
            f'<path d="M1 13V3.5h5l1.5 1.5H15V13z" fill="none" stroke="{color}" stroke-width="1.2" stroke-linejoin="round"/></svg>')


def build_icons(icon_dir):
    icon_dir.mkdir(parents=True, exist_ok=True)
    defs = {}
    for key, (code, color) in CHIP.items():
        (icon_dir / f"{key}.svg").write_text(chip_svg(code, color))
        defs[f"_{key}"] = {"iconPath": f"./{key}.svg"}
    (icon_dir / "file.svg").write_text(plain_file_svg())
    defs["_file"] = {"iconPath": "./file.svg"}
    colors = {"plain": FOLDER_PLAIN, **{c.lstrip("#"): c for c in sorted(set(FOLDER_KINDS.values()))}}
    for name, color in colors.items():
        for state in ("open", "shut"):
            (icon_dir / f"folder-{name}-{state}.svg").write_text(folder_svg(color, state == "open"))
            defs[f"_folder_{name}_{state}"] = {"iconPath": f"./folder-{name}-{state}.svg"}
    theme = {
        "hidesExplorerArrows": False,
        "iconDefinitions": defs,
        "file": "_file",
        "folder": "_folder_plain_shut",
        "folderExpanded": "_folder_plain_open",
        "rootFolder": "_folder_plain_shut",
        "rootFolderExpanded": "_folder_plain_open",
        "fileExtensions": {ext: f"_{k}" for ext, k in EXT.items()},
        "fileNames": {n: f"_{k}" for n, k in NAMES.items()},
        "folderNames": {n: f"_folder_{c.lstrip('#')}_shut" for n, c in FOLDER_KINDS.items()},
        "folderNamesExpanded": {n: f"_folder_{c.lstrip('#')}_open" for n, c in FOLDER_KINDS.items()},
        "languageIds": {"python": "_py", "jupyter": "_nb", "markdown": "_md", "latex": "_tex", "json": "_json",
                        "jsonc": "_json", "yaml": "_yml", "toml": "_toml", "shellscript": "_sh", "html": "_html",
                        "css": "_css", "javascript": "_js", "typescript": "_ts", "sql": "_sql", "bibtex": "_bib"},
    }
    (icon_dir / "amber-signal-icons.json").write_text(json.dumps(theme, indent=2))


# ================================================================ write
def build():
    themes = ROOT / "themes"
    themes.mkdir(exist_ok=True)
    theme = {
        "$schema": "vscode://schemas/color-theme",
        "name": "Amber Signal",
        "type": "dark",
        "semanticHighlighting": True,
        "colors": COLORS,
        "tokenColors": [{"name": n, "scope": s, "settings": v} for n, s, v in TOKENS],
        "semanticTokenColors": SEMANTIC,
    }
    (themes / "amber-signal-color-theme.json").write_text(json.dumps(theme, indent=2) + "\n")
    icons = ROOT / "icons"
    for old in icons.glob("*.svg"):
        old.unlink()
    build_icons(icons)
    print(len(COLORS), "UI colors,", len(TOKENS), "token rules,", len(CHIP), "file chips")


if __name__ == "__main__":
    build()
