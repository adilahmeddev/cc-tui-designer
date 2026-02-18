# Textual Widget Catalog

Complete reference of Textual widgets for TUI mockup design. Organized by category.

## Layout Containers

### Horizontal
Arranges children side by side. Use for toolbars, split panels, button bars.
```python
from textual.containers import Horizontal
with Horizontal():
    yield Widget1()
    yield Widget2()
```
CSS: Control child sizing with `width: 1fr`, `width: 30`, `width: 50%`.

### Vertical
Stacks children top to bottom. Default container behavior.
```python
from textual.containers import Vertical
with Vertical():
    yield Widget1()
    yield Widget2()
```

### VerticalScroll / HorizontalScroll
Same as Vertical/Horizontal but with scrolling. Use for content that may overflow.
```python
from textual.containers import VerticalScroll
with VerticalScroll():
    for i in range(100):
        yield Static(f"Line {i}")
```

### Center / Middle
Center content horizontally / vertically.
```python
from textual.containers import Center, Middle
with Center():
    with Middle():
        yield Static("Centered content")
```

### Container
Generic container. Useful when you need to apply CSS to a group without layout behavior.
```python
from textual.containers import Container
with Container(id="panel"):
    yield Static("Inside panel")
```

### Grid
CSS grid layout. Define in CSS, not in Python.
```css
Screen {
    layout: grid;
    grid-size: 3 2;  /* 3 columns, 2 rows */
    grid-gutter: 1;
}
```

## Text & Display

### Static
Display static or reactive text. The most basic widget.
```python
yield Static("Hello World")
yield Static("Styled", classes="highlight")
# Update later:
widget.update("New text")
```

### Label
Semantic label for form fields. Renders like Static but with label semantics.
```python
yield Label("Username:")
```

### RichLog
Scrolling log of Rich renderables. Supports markup and highlighting.
```python
from textual.widgets import RichLog
log = RichLog(highlight=True, markup=True)
log.write("[bold red]Error:[/] Something failed")
log.write(Text("styled text", style="green"))
```

### Log
Simpler text-only log widget. Use for plain text output.
```python
from textual.widgets import Log
log = Log(auto_scroll=True)
log.write_line("Plain text line")
```

### Markdown / MarkdownViewer
Render markdown content. MarkdownViewer adds a table of contents.
```python
from textual.widgets import Markdown, MarkdownViewer
yield Markdown("# Hello\n\nThis is **bold**")
yield MarkdownViewer("# With TOC\n\n## Section 1\n\nContent")
```

### Rule
Horizontal divider line.
```python
from textual.widgets import Rule
yield Rule()
yield Rule(line_style="heavy")
yield Rule(line_style="double")
```

### Pretty
Display any Python object with Rich pretty printing.
```python
from textual.widgets import Pretty
yield Pretty({"key": "value", "list": [1, 2, 3]})
```

## Input Widgets

### Input
Single-line text input.
```python
from textual.widgets import Input
yield Input(placeholder="Enter text...", id="name")
yield Input(password=True, placeholder="Password")
yield Input(type="integer", placeholder="Number only")
```
Events: `Input.Changed`, `Input.Submitted`

### TextArea
Multi-line text editor with syntax highlighting.
```python
from textual.widgets import TextArea
yield TextArea(language="python", theme="monokai")
yield TextArea("initial text", read_only=True, show_line_numbers=True)
```
Supported languages: python, javascript, rust, go, json, yaml, toml, markdown, sql, css, html, and more.

### Button
Clickable button with variants.
```python
from textual.widgets import Button
yield Button("Submit", variant="success", id="submit")
yield Button("Cancel", variant="default")
yield Button("Delete", variant="error")
yield Button("Warning", variant="warning")
```
Variants: `default`, `success`, `warning`, `error`, `primary`
Events: `Button.Pressed`

### Switch
Toggle on/off.
```python
from textual.widgets import Switch
yield Switch(value=True, id="dark-mode")
```
Events: `Switch.Changed`

### Checkbox
Labeled toggle.
```python
from textual.widgets import Checkbox
yield Checkbox("Enable notifications", value=True)
```
Events: `Checkbox.Changed`

### RadioButton / RadioSet
Mutually exclusive options.
```python
from textual.widgets import RadioButton, RadioSet
with RadioSet():
    yield RadioButton("Option A", value=True)
    yield RadioButton("Option B")
    yield RadioButton("Option C")
```
Events: `RadioSet.Changed`

### Select
Dropdown selection.
```python
from textual.widgets import Select
yield Select(
    [("Option 1", "val1"), ("Option 2", "val2"), ("Option 3", "val3")],
    value="val1",
    prompt="Choose one",
)
```
Events: `Select.Changed`

### SelectionList
Multi-select list with checkboxes.
```python
from textual.widgets import SelectionList
yield SelectionList(
    ("Item A", "a", True),   # (label, value, selected)
    ("Item B", "b"),
    ("Item C", "c", True),
)
```

## Data Display

### DataTable
Spreadsheet-like table with sorting and cursor.
```python
from textual.widgets import DataTable
table = DataTable()
table.add_columns("Name", "Age", "City")
table.add_rows([
    ("Alice", "30", "NYC"),
    ("Bob", "25", "LA"),
])
table.cursor_type = "row"  # "row", "cell", "column", "none"
```
Events: `DataTable.RowSelected`, `DataTable.CellSelected`, `DataTable.HeaderSelected`

### ListView / ListItem
Scrollable list of selectable items.
```python
from textual.widgets import ListView, ListItem, Label
yield ListView(
    ListItem(Label("Item 1")),
    ListItem(Label("Item 2")),
    ListItem(Label("Item 3")),
)
```
Events: `ListView.Selected`, `ListView.Highlighted`

### Tree
Hierarchical tree view.
```python
from textual.widgets import Tree
tree = Tree("Root")
branch = tree.root.add("Branch 1")
branch.add_leaf("Leaf A")
branch.add_leaf("Leaf B")
tree.root.add("Branch 2").add_leaf("Leaf C")
```
Events: `Tree.NodeSelected`, `Tree.NodeHighlighted`

### DirectoryTree
File system tree (extends Tree).
```python
from textual.widgets import DirectoryTree
from pathlib import Path
yield DirectoryTree(Path.home())
yield DirectoryTree("./src", id="project-tree")
```
Events: `DirectoryTree.FileSelected`, `DirectoryTree.DirectorySelected`

### Sparkline
Inline mini chart.
```python
from textual.widgets import Sparkline
yield Sparkline([1, 3, 7, 2, 5, 9, 4, 6, 8], summary_function=max)
```

### ProgressBar
Progress indicator.
```python
from textual.widgets import ProgressBar
bar = ProgressBar(total=100, show_eta=True)
bar.advance(25)  # Now at 25%
```

### Digits
Large-font numeric display.
```python
from textual.widgets import Digits
yield Digits("12:45:30")
yield Digits("$1,234.56")
```

## Navigation & Structure

### Header
App header with title and optional clock.
```python
from textual.widgets import Header
yield Header(show_clock=True)
```
Title comes from `App.TITLE` or `App.title`.

### Footer
Keybinding display bar.
```python
from textual.widgets import Footer
yield Footer()
```
Automatically shows keybindings from `App.BINDINGS`.

### TabbedContent / TabPane
Tabbed interface for organizing content.
```python
from textual.widgets import TabbedContent, TabPane
with TabbedContent():
    with TabPane("Tab 1", id="tab1"):
        yield Static("Content for tab 1")
    with TabPane("Tab 2", id="tab2"):
        yield Static("Content for tab 2")
    with TabPane("Tab 3", id="tab3"):
        yield Static("Content for tab 3")
```
Events: `TabbedContent.TabActivated`

### ContentSwitcher
Switch between content panels programmatically.
```python
from textual.widgets import ContentSwitcher, Static
with ContentSwitcher(initial="page1"):
    yield Static("Page 1 content", id="page1")
    yield Static("Page 2 content", id="page2")
# Switch: switcher.current = "page2"
```

### Collapsible
Expandable/collapsible section.
```python
from textual.widgets import Collapsible
with Collapsible(title="Advanced Settings", collapsed=True):
    yield Static("Hidden content revealed on expand")
```

## Overlays

### LoadingIndicator
Animated loading spinner.
```python
from textual.widgets import LoadingIndicator
yield LoadingIndicator()
```

### Placeholder
Development placeholder with size info.
```python
from textual.widgets import Placeholder
yield Placeholder("Sidebar")
yield Placeholder(variant="text")  # Shows lorem ipsum
```

## Widget Composition Tips

### Custom Widgets
Create reusable compound widgets:
```python
class StatusCard(Static):
    def __init__(self, title: str, value: str) -> None:
        self.card_title = title
        self.card_value = value
        super().__init__()

    def compose(self) -> ComposeResult:
        yield Static(self.card_title, classes="card-title")
        yield Static(self.card_value, classes="card-value")
```

### Reactive Attributes
Auto-update widgets when values change:
```python
from textual.reactive import reactive

class Counter(Static):
    count: reactive[int] = reactive(0)

    def render(self) -> str:
        return f"Count: {self.count}"

    def watch_count(self, value: int) -> None:
        # Called when count changes
        pass
```

### Dynamic Content
Add/remove widgets at runtime:
```python
async def add_item(self) -> None:
    await self.mount(Static("New item"), after=self.query_one("#target"))

def remove_item(self) -> None:
    self.query_one("#old-item").remove()
```
