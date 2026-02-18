# TUI Designer

A Claude Code plugin for designing terminal user interfaces. Generates runnable [Textual](https://textual.textualize.io/) (Python) mockups from natural language descriptions.

## What It Does

Describe a TUI concept and Claude generates a standalone Python script you can run immediately to see the design in your terminal. The mockups include realistic sample data, keyboard navigation, and dark/light theme support.

This is for **visual prototyping** — the mockups show what a TUI would look like, not production-ready applications.

## Prerequisites

- Python 3.8+
- `pip install textual`

## Usage

### Automatic (Skill)

Just describe what you want in conversation:

- "Design a TUI for monitoring server metrics"
- "Create a terminal file browser with a preview panel"
- "Build a TUI mockup of a settings form"
- "Prototype a log viewer with filtering"

Claude will automatically activate the TUI design skill and generate a runnable mockup.

### Explicit (Command)

```
/design-tui a dashboard with CPU, memory, and network stats
```

### Running Mockups

```bash
pip install textual
python tui-mockup-dashboard.py
```

## Included Examples

The plugin includes reference mockups in `skills/tui-design/examples/`:

| Example | Description |
|---------|-------------|
| `dashboard.py` | System monitoring dashboard with stat cards, log, and process table |
| `file-browser.py` | Two-panel file browser with directory tree and preview |
| `form.py` | Settings form with inputs, switches, selects, and radio buttons |
| `log-viewer.py` | Log viewer with search and level filtering |

Run any example directly:

```bash
cd skills/tui-design/examples
python dashboard.py
```

## Installation

```bash
claude --plugin-dir /path/to/tui-designer
```

## Components

- **Skill**: `tui-design` — Textual widget catalog, CSS patterns, and design knowledge
- **Command**: `/design-tui` — Explicit command for generating TUI mockups
