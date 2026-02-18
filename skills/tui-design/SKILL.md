---
name: TUI Design
description: This skill should be used when the user asks to "design a TUI", "create a terminal UI", "build a TUI mockup", "make a terminal interface", "prototype a TUI", "design a terminal dashboard", "create a terminal app layout", "build a Textual app", or mentions designing terminal user interfaces, TUI wireframes, Textual prototypes, or terminal mockups.
version: 0.1.0
---

# TUI Design with Textual

Generate runnable TUI mockups using [Textual](https://textual.textualize.io/) (Python). Mockups are standalone `.py` scripts the user can run immediately to see the design in their terminal. The goal is rapid visual prototyping — not production wiring.

## Core Workflow

1. Understand the user's TUI concept (what screens, panels, data it shows)
2. Choose an appropriate layout pattern from the reference files
3. Select widgets from the widget catalog that match the needed UI elements
4. Generate a single standalone `.py` file with embedded CSS
5. Save the file in the user's current working directory
6. Provide run instructions: `pip install textual && python <filename>.py`

## Design Principles

- **Standalone files** — Generate each mockup as a single `.py` file with CSS embedded as a class variable. No external dependencies beyond `textual`.
- **Realistic sample data** — Populate tables, lists, and logs with plausible mock data so the UI feels alive. Never leave widgets empty.
- **Descriptive naming** — Name the output file after what it represents (e.g., `tui-mockup-file-browser.py`, `tui-mockup-dashboard.py`).
- **Always include Header + Footer** — `Header(show_clock=True)` and `Footer()` provide app chrome and show keybindings for free.
- **Always include keybindings** — At minimum: `q` to quit, `d` to toggle dark/light mode. Add contextual bindings where useful.
- **Use design tokens** — Prefer `$primary-background`, `$accent`, `$success`, `$error`, `$text-muted` over hardcoded colors for theme compatibility.
- **Keep it visual** — The mockup should look good on first run. Invest in layout polish, spacing, and border styling.

## App Structure Template

Every mockup follows this skeleton:

```python
from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Header, Footer

class MockupNameApp(App):
    TITLE = "Mockup Name"

    CSS = """
    /* Layout and styling here */
    """

    BINDINGS = [
        ("q", "quit", "Quit"),
        ("d", "toggle_dark", "Dark/Light"),
    ]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        # ... layout and widgets ...
        yield Footer()

    def action_toggle_dark(self) -> None:
        self.theme = (
            "textual-light" if self.theme == "textual-dark"
            else "textual-dark"
        )

if __name__ == "__main__":
    MockupNameApp().run()
```

## Common Layout Patterns

### Sidebar + Content
Two-panel split — fixed-width sidebar with flexible content area.
```css
Screen { layout: horizontal; }
#sidebar { width: 30; border-right: tall $primary-background; }
#content { width: 1fr; }
```

### Dashboard Grid
Card-based dashboard with stats and data panels.
```css
Screen { layout: grid; grid-size: 3 2; grid-gutter: 1; padding: 1; }
.card { border: tall $primary-background; padding: 1; }
```

### Centered Form/Dialog
Modal-like centered content with constrained width.
```css
Screen { align: center middle; }
#dialog { width: 60; max-height: 80%; border: tall $primary-background; padding: 1 2; }
```

### Toolbar + Content + Status Bar
Classic app layout with docked bars.
```css
#toolbar { dock: top; height: 3; background: $primary-background; }
#status { dock: bottom; height: 1; background: $primary-background; }
```

For detailed layout CSS patterns, consult `references/css-patterns.md`.

## Widget Selection Guide

| Need | Widget | Notes |
|------|--------|-------|
| Tabular data | `DataTable` | Add columns, rows; supports cursor modes |
| Tree/hierarchy | `Tree` or `DirectoryTree` | Expandable nodes |
| Text input | `Input` | Single line, supports placeholder and types |
| Multi-line text | `TextArea` | Syntax highlighting, line numbers |
| Toggle | `Switch` or `Checkbox` | Switch for on/off, Checkbox for labeled |
| Selection | `Select` or `RadioSet` | Dropdown or radio buttons |
| Scrolling log | `RichLog` or `Log` | RichLog for styled, Log for plain |
| Tabs | `TabbedContent` + `TabPane` | Tabbed interface |
| Progress | `ProgressBar` | With optional ETA |
| Large numbers | `Digits` | Clock-style display |
| Charts | `Sparkline` | Inline mini chart |
| Buttons | `Button` | Variants: success, error, warning, primary |
| Divider | `Rule` | Horizontal line separator |
| Expandable | `Collapsible` | Show/hide sections |
| Lists | `ListView` + `ListItem` | Selectable scrollable list |

For complete widget API details, consult `references/widget-catalog.md`.

## Custom Composite Widgets

For repeated UI elements (stat cards, panels with titles), create simple custom widgets:

```python
class StatCard(Static):
    def __init__(self, label: str, value: str) -> None:
        self.label = label
        self.value = value
        super().__init__()

    def compose(self) -> ComposeResult:
        yield Static(self.label, classes="stat-label")
        yield Static(self.value, classes="stat-value")
```

Keep custom widgets minimal — they exist to reduce repetition in `compose()`, not to build a component library.

## Event Handling

Wire up basic interactivity to make the mockup feel responsive:

```python
def on_button_pressed(self, event: Button.Pressed) -> None:
    if event.button.id == "save-btn":
        self.query_one("#status", Static).update("Saved!")

def on_data_table_row_selected(self, event: DataTable.RowSelected) -> None:
    self.query_one("#detail", Static).update(f"Selected row {event.cursor_row}")

def on_input_submitted(self, event: Input.Submitted) -> None:
    self.query_one(RichLog).write(event.value)
```

Focus on visible feedback (status updates, content changes) rather than data persistence.

## Codebase-Aware Design

When working in a project that already uses a TUI framework (ratatui, Bubble Tea, Ink, etc.), generate **both** the Textual mockup and a translation guide.

### Detection

Before generating a mockup, check for existing TUI framework usage:
- **Rust**: Look for `ratatui` or `cursive` in `Cargo.toml`
- **Go**: Look for `bubbletea` or `lipgloss` in `go.mod`
- **JS/TS**: Look for `ink` or `blessed` in `package.json`
- **Python**: Look for `urwid` in requirements — if `textual` is already present, no translation needed

### Workflow

1. Generate the Textual mockup as usual (the visual prototype)
2. Save a companion `tui-mockup-<name>-translation.md` alongside the `.py` file
3. The translation guide maps each mockup widget/layout to its native equivalent

### Translation Guide Format

```markdown
## Translation Guide: [Mockup Name] → [Framework]

### Layout Structure
- [Textual layout description] → [native code snippet]

### Widget Mapping
| Mockup Widget | Native Widget | Notes |
|---------------|---------------|-------|
| DataTable     | ratatui::Table | Use Table::new(rows).widths([...]) |

### Key Differences
- [Architectural difference, e.g. "ratatui is immediate-mode — re-render each frame"]

### Suggested Dependencies
- [crate/package]: [what it provides]
```

For complete widget-to-widget mappings across frameworks, consult `references/framework-mappings.md`.

## Additional Resources

### Reference Files

For detailed widget APIs, CSS patterns, and framework translations, consult:
- **`references/widget-catalog.md`** — Complete widget catalog with usage examples for every Textual widget
- **`references/css-patterns.md`** — Layout patterns, sizing, borders, colors, and common UI component CSS
- **`references/framework-mappings.md`** — Widget and layout mappings from Textual to ratatui, Bubble Tea, Ink, and other TUI frameworks

### Example Mockups

Working example mockups in `examples/` demonstrate common TUI patterns:
- **`examples/dashboard.py`** — Monitoring dashboard with stat cards, log panel, and process table
- **`examples/file-browser.py`** — Two-panel file browser with directory tree and file preview
- **`examples/form.py`** — Settings form with inputs, switches, selects, radio buttons, and checkboxes
- **`examples/log-viewer.py`** — Log viewer with search filtering, level filtering, and styled output

Study these examples before generating mockups to follow established patterns. Adapt the closest matching example as a starting point when the user's request resembles one of these patterns.
