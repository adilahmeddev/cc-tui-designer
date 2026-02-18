# TUI Framework Translation Mappings

When the user's codebase uses a TUI framework other than Textual, generate a translation guide alongside the mockup. This reference maps Textual widgets and concepts to their equivalents in popular TUI frameworks.

## Detecting the Framework

Identify the user's TUI framework by checking:

| Framework | Language | Detection signals |
|-----------|----------|-------------------|
| Ratatui | Rust | `ratatui` in Cargo.toml, `use ratatui::` imports |
| Cursive | Rust | `cursive` in Cargo.toml |
| Bubble Tea | Go | `bubbletea` in go.mod, `tea.Model` in code |
| Lip Gloss | Go | `lipgloss` in go.mod (styling companion to Bubble Tea) |
| Ink | JS/TS | `ink` in package.json, `<Box>` JSX components |
| Blessed | JS | `blessed` in package.json |
| Ncurses | C/C++ | `#include <ncurses.h>`, `libncurses` in build |
| Urwid | Python | `urwid` in requirements.txt |
| Rich/Textual | Python | Already native — no translation needed |

## Ratatui (Rust)

Architecture: Immediate-mode rendering. The app owns a render loop, calling `frame.render_widget()` each tick. State is managed manually in structs.

### Widget Mappings

| Textual | Ratatui | Notes |
|---------|---------|-------|
| `Static` | `Paragraph` | `Paragraph::new("text").block(Block::default().borders(Borders::ALL))` |
| `Header` | `Block` with title | `Block::default().title("App Name").borders(Borders::TOP)` rendered at top |
| `Footer` | Custom render | Render a `Paragraph` at the bottom with keybinding hints |
| `DataTable` | `Table` | `Table::new(rows).header(header_row).widths([...])` |
| `Tree` / `DirectoryTree` | `ratatui-tree-widget` crate | Or custom recursive render with `List` |
| `Input` | `tui-input` or `tui-textarea` crate | No built-in input; use community crates |
| `TextArea` | `tui-textarea` crate | Multi-line editing via `tui-textarea` |
| `Button` | Custom `Paragraph` + input handler | No built-in button; render styled text, handle key events |
| `Switch` / `Checkbox` | Custom render | Render `[x]` / `[ ]` with `Paragraph`, toggle on keypress |
| `Select` | `List` with state | `List::new(items).highlight_style(...)` with `ListState` |
| `RadioSet` | Custom `List` | Render `(o)` / `( )` items, track selected index |
| `RichLog` / `Log` | `Paragraph` with scroll | Store lines in a `Vec`, render visible window with `Paragraph` |
| `ListView` | `List` | `List::new(items)` with `ListState` for selection |
| `ProgressBar` | `Gauge` | `Gauge::default().percent(50).label("Loading...")` |
| `Sparkline` | `Sparkline` | `Sparkline::default().data(&[1, 3, 7, 2])` — native support |
| `TabbedContent` | `Tabs` + `ContentSwitcher` | `Tabs::new(titles)` for tab bar, switch rendered content below |
| `Rule` | Manual | Render a `Paragraph` with `"─".repeat(width)` |
| `Collapsible` | Custom state toggle | Track collapsed state, conditionally render children |

### Layout Mappings

| Textual CSS | Ratatui | Notes |
|-------------|---------|-------|
| `layout: horizontal` | `Layout::horizontal([...])` | `Layout::horizontal([Constraint::Length(30), Constraint::Fill(1)])` |
| `layout: vertical` | `Layout::vertical([...])` | Default stacking |
| `layout: grid` | Nested `Layout` | Combine horizontal + vertical layouts |
| `width: 30` | `Constraint::Length(30)` | Fixed size |
| `width: 1fr` | `Constraint::Fill(1)` | Flex fill |
| `width: 50%` | `Constraint::Percentage(50)` | Percentage |
| `dock: top` | First chunk in vertical layout | Reserve top area with `Constraint::Length(n)` |
| `border: tall` | `Block::default().borders(Borders::ALL)` | `.border_type(BorderType::Thick)` for thick |
| `align: center middle` | `Paragraph::new(...).alignment(Alignment::Center)` | Or use `Layout` with `Constraint::Fill` padding |

### Styling

| Textual CSS | Ratatui | Notes |
|-------------|---------|-------|
| `color: $success` | `Style::default().fg(Color::Green)` | Map design tokens to `Color` enum |
| `text-style: bold` | `.add_modifier(Modifier::BOLD)` | Chain modifiers |
| `background: $primary-background` | `.bg(Color::DarkGray)` | Approximate with terminal colors |

### Example Translation

Textual mockup pattern:
```python
with Horizontal():
    with Vertical(id="sidebar"):   # width: 30
        yield Tree("Files")
    with Vertical(id="content"):   # width: 1fr
        yield DataTable()
```

Ratatui equivalent:
```rust
let chunks = Layout::horizontal([
    Constraint::Length(30),
    Constraint::Fill(1),
])
.split(frame.area());

// Left: tree (using ratatui-tree-widget or custom List)
frame.render_widget(tree_widget, chunks[0]);

// Right: table
frame.render_stateful_widget(table, chunks[1], &mut table_state);
```

## Bubble Tea (Go)

Architecture: Elm architecture (Model-Update-View). The `Model` struct holds state, `Update` handles messages, `View` renders to string.

### Widget Mappings

| Textual | Bubble Tea | Notes |
|---------|------------|-------|
| `Static` | Direct string in `View()` | Just return styled strings |
| `Header` / `Footer` | String concat in `View()` | Render as first/last line in view |
| `DataTable` | `bubbles/table` | `table.New(columns, rows)` |
| `Tree` | Custom or `bubbles/list` | No built-in tree; build with indentation + list |
| `Input` | `bubbles/textinput` | `textinput.New()` with placeholder |
| `TextArea` | `bubbles/textarea` | `textarea.New()` |
| `Button` | Custom string render | Style text, handle key in `Update()` |
| `Switch` / `Checkbox` | Custom toggle | Track bool, render `[x]`/`[ ]` |
| `Select` | `bubbles/list` | List with filtering |
| `RichLog` / `Log` | `bubbles/viewport` | Scrollable text viewport |
| `ListView` | `bubbles/list` | `list.New(items, delegate, w, h)` |
| `ProgressBar` | `bubbles/progress` | `progress.New()` |
| `Sparkline` | `bubbles/sparkline` | Native support |
| `TabbedContent` | Custom state | Track active tab index, switch view content |
| `Collapsible` | Custom state | Track collapsed bool, conditionally render |

### Layout with Lip Gloss

| Textual CSS | Lip Gloss | Notes |
|-------------|-----------|-------|
| `layout: horizontal` | `lipgloss.JoinHorizontal(...)` | Join rendered strings side by side |
| `layout: vertical` | `lipgloss.JoinVertical(...)` | Stack rendered strings |
| `width: 30` | `.Width(30)` | On style |
| `border: tall` | `.Border(lipgloss.NormalBorder())` | `.BorderForeground(color)` |
| `padding: 1 2` | `.Padding(1, 2)` | Vertical, horizontal |
| `color: $success` | `.Foreground(lipgloss.Color("10"))` | ANSI color codes |
| `text-style: bold` | `.Bold(true)` | Chain on style |
| `align: center` | `.Align(lipgloss.Center)` | On style |

### Example Translation

Textual mockup:
```python
with Horizontal():
    with Vertical(id="sidebar"):
        yield Tree("Files")
    with Vertical(id="content"):
        yield DataTable()
```

Bubble Tea equivalent:
```go
func (m model) View() string {
    sidebar := sidebarStyle.Render(m.tree.View())
    content := contentStyle.Render(m.table.View())
    return lipgloss.JoinHorizontal(lipgloss.Top, sidebar, content)
}

var sidebarStyle = lipgloss.NewStyle().
    Width(30).
    Border(lipgloss.NormalBorder())

var contentStyle = lipgloss.NewStyle().
    Width(m.width - 30).
    Border(lipgloss.NormalBorder())
```

## Ink (React/JS/TS)

Architecture: React component model rendered to terminal. JSX with `<Box>`, `<Text>`, and hooks.

### Widget Mappings

| Textual | Ink | Notes |
|---------|-----|-------|
| `Static` | `<Text>` | `<Text bold color="green">Hello</Text>` |
| `Header` / `Footer` | `<Box>` with border | Position at top/bottom of layout |
| `DataTable` | `ink-table` package | `<Table data={rows} />` |
| `Tree` | Custom recursive `<Box>` | Or `ink-tree` community package |
| `Input` | `ink-text-input` | `<TextInput value={val} onChange={setVal} />` |
| `TextArea` | `ink-text-input` multiline | Limited; may need custom |
| `Button` | `<Box>` + `useInput` hook | Styled box responding to enter key |
| `Switch` / `Checkbox` | `ink-select-input` or custom | Render toggle characters |
| `Select` | `ink-select-input` | `<SelectInput items={items} onSelect={...} />` |
| `RichLog` | `<Static>` + `<Text>` | Ink's `<Static>` for log-like output |
| `ListView` | `ink-select-input` | Scrollable list with selection |
| `ProgressBar` | `ink-progress-bar` | `<ProgressBar percent={0.5} />` |
| `Spinner` | `ink-spinner` | `<Spinner type="dots" />` |
| `TabbedContent` | `ink-tab` or custom state | Track tab index, conditionally render |

### Layout Mappings

| Textual CSS | Ink JSX | Notes |
|-------------|---------|-------|
| `layout: horizontal` | `<Box flexDirection="row">` | Default is row |
| `layout: vertical` | `<Box flexDirection="column">` | Stack children |
| `width: 30` | `<Box width={30}>` | Fixed width |
| `width: 1fr` | `<Box flexGrow={1}>` | Flex fill |
| `border: tall` | `<Box borderStyle="single">` | `"single"`, `"double"`, `"round"`, `"bold"` |
| `padding: 1` | `<Box padding={1}>` | Or `paddingX`, `paddingY` |

## Translation Guide Template

When generating a translation guide alongside a mockup, follow this format:

```markdown
## Translation Guide: [Mockup Name] → [Target Framework]

### Layout Structure
- [Textual layout] → [Native equivalent with code snippet]

### Widget Mapping
| Mockup Widget | Native Widget | Implementation Notes |
|---------------|---------------|---------------------|
| [widget] | [equivalent] | [specific details] |

### Key Differences
- [Important architectural difference 1]
- [Important architectural difference 2]

### Suggested Crate/Package Dependencies
- [dependency]: [purpose]
```
