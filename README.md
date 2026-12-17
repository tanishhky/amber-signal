# Amber Signal

[![Downloads across Open VSX, the VS Code Marketplace, JetBrains Marketplace and GitHub](https://img.shields.io/endpoint?url=https%3A%2F%2Fwww.tanishkyadav.me%2Fapi%2Fdownloads%3Fp%3Damber-signal)](#install)

A black theme for VS Code and the editors built on it (Antigravity IDE, Cursor, Windsurf, VSCodium), in the style of a market data terminal. It comes with a matching file icon theme, and the same palette is ported to JetBrains IDEs, Zed and three terminals.

![Amber Signal in VS Code](images/screenshot.png)

## How it reads

Every color has one job.

- **Amber is focus or a reserved word.** The selected file, the active tab, the indent guide of the folder you are in, the cursor and the current line number are amber. So are `def`, `return`, `if`, `None` and every other reserved word, in bold. Nothing else is amber.
- **Your own names stay quiet.** Variables are ivory. Parameters are ivory italic. Functions are blue, types are teal, attributes are slate. Only reserved words and the names on `def` and `class` lines are bold.
- **Strong color means state.** Violet is edited, green is new, gold is a warning, red is an error. You see them in the gutter, the file tree, the tabs and the scrollbar.
- **File types are two-letter chips.** `PY`, `NB`, `MD`, `TX` and 32 more, each in its own color. Common project folders (`src`, `tests`, `notebooks`, `data`, `docs`, `scripts`, `results`) get their own folder color.

The canvas is pure black. Header bands are deep midnight blue, and every panel and tab has a visible edge.

## Install

1. Install **Amber Signal** from the extensions view.
2. Run **Preferences: Color Theme** and pick **Amber Signal**.
3. Run **Preferences: File Icon Theme** and pick **Amber Signal Icons**.

## Recommended settings

```jsonc
{
  // lets parameters, types and functions get their own colors
  "editor.semanticHighlighting.enabled": true,
  // the amber guide shows which folder holds the selected file
  "workbench.tree.renderIndentGuides": "always",
  // shows the folder next to the file name in each tab
  "workbench.editor.labelFormat": "short",
  "editor.renderLineHighlight": "all",
  "editor.minimap.enabled": false
}
```

For Python, the variable, parameter and type colors come from semantic tokens, so use a language server that sends them: Pylance in VS Code, or basedpyright in editors that use Open VSX.

The screenshot uses SF Mono, which ships with macOS inside Terminal.app. Any monospace font works.

## File chips

| Chip | Files |
|---|---|
| `PY` | Python |
| `NB` | Jupyter notebooks |
| `MD` | Markdown |
| `TX`, `BB` | LaTeX, BibTeX |
| `PD` | PDF |
| `CV`, `DT`, `XL` | CSV and TSV; Parquet, Feather, HDF5, pickle, NumPy, SQLite; Excel |
| `{}` | JSON |
| `YM`, `TM`, `CF`, `EV` | YAML, TOML, other config files, .env |
| `SH`, `JS`, `TS`, `HT`, `CS` | Shell, JavaScript, TypeScript, HTML, CSS |
| `SQ`, `R`, `C`, `C+`, `JV`, `RS`, `GO` | SQL, R, C, C++, Java, Rust, Go |
| `IM`, `VD`, `DC`, `PP`, `ZP` | Images, video, Word, PowerPoint, archives |
| `GT`, `LK`, `LG`, `LI`, `DK` | Git files, lock files, logs, licenses, Dockerfile |

## Other editors and terminals

The same palette and rules, without the file chips, which only VS Code-family editors can show.

| Where | Files | Install |
|---|---|---|
| Zed | [`zed/`](zed) | Clone this repo, run **zed: install dev extension** and pick the `zed` folder, then choose **Amber Signal** in the theme selector. |
| JetBrains IDEs (PyCharm, IntelliJ IDEA and others, 2023.3 or later) | [`jetbrains/`](jetbrains) | Download `amber-signal-jetbrains-<version>.jar` from [Releases](https://github.com/tanishhky/amber-signal/releases), then **Settings > Plugins >** gear icon **> Install Plugin from Disk**. |
| iTerm2 | [`terminal/Amber Signal.itermcolors`](terminal) | **Settings > Profiles > Colors > Color Presets > Import**, then pick it from the same menu. |
| Terminal.app | [`terminal/Amber Signal.terminal`](terminal) | Open the file, then set **Amber Signal** as the default in **Settings > Profiles**. |
| Warp | [`terminal/amber_signal.yaml`](terminal) | Copy it to `~/.warp/themes/`, then pick it in **Settings > Appearance > Themes**. |

### In a JetBrains IDE

PyCharm with the editor scheme and the UI theme. Amber marks the open file and every reserved word; the gutter shows edited lines in violet and new lines in green.

![Amber Signal in PyCharm: project tree and editor](images/jetbrains-editor.png)

| Changes waiting to commit | An error and a warning |
|---|---|
| ![Commit panel: modified files in violet, the new file in green](images/jetbrains-changes.png) | ![Problems panel: an unresolved name in red, a type mismatch in gold](images/jetbrains-problems.png) |

## Build from source

Colors live as constants at the top of `scripts/build.py`. The ports read them from there.

```sh
python3 scripts/build.py      # rewrites themes/ and icons/
python3 scripts/ports.py      # rewrites zed/, jetbrains/, terminal/ and dist/*.jar
npx @vscode/vsce package      # builds the .vsix
```

## License

MIT
