# Textual CSS Patterns

Layout and styling reference for Textual TUI mockups.

## CSS Basics

Textual CSS is applied via the `CSS` class variable or `.tcss` files. It's a subset of web CSS tailored for terminal rendering.

```python
class MyApp(App):
    CSS = """
    Screen {
        layout: horizontal;
    }
    #sidebar {
        width: 30;
    }
    """
```

### Selectors

```css
/* By type */
Button { ... }
DataTable { ... }

/* By ID */
#sidebar { ... }
#main-content { ... }

/* By class */
.highlighted { ... }
.error-text { ... }

/* Nested */
#sidebar Button { ... }
Vertical > Static { ... }

/* Pseudo-classes */
Button:hover { background: $accent; }
Button:focus { border: tall $accent; }
Input.-invalid { border: tall $error; }
ListItem.-highlight { background: $accent 20%; }
```

## Layout Patterns

### Two-Panel Split (Sidebar + Content)

The most common TUI pattern. Sidebar with fixed width, content fills remaining space.

```css
Screen {
    layout: horizontal;
}

#sidebar {
    width: 30;
    border-right: tall $primary-background;
}

#content {
    width: 1fr;
}
```

```python
def compose(self) -> ComposeResult:
    with Horizontal():
        yield Vertical(id="sidebar")
        yield Vertical(id="content")
```

### Three-Panel (Sidebar + Main + Detail)

For master-detail interfaces.

```css
Screen {
    layout: horizontal;
}

#sidebar {
    width: 25;
    border-right: tall $primary-background;
}

#main {
    width: 2fr;
}

#detail {
    width: 1fr;
    border-left: tall $primary-background;
}
```

### Top Bar + Content + Status Bar

Classic application layout with docked elements.

```css
#toolbar {
    dock: top;
    height: 3;
    background: $primary-background;
}

#content {
    height: 1fr;
}

#status {
    dock: bottom;
    height: 1;
    background: $primary-background;
}
```

### Grid Dashboard

For card-based dashboards with uniform cells.

```css
Screen {
    layout: grid;
    grid-size: 3 2;        /* columns rows */
    grid-gutter: 1;
    grid-rows: 1fr 1fr;
    padding: 1;
}

.card {
    border: tall $primary-background;
    padding: 1;
}
```

### Centered Dialog / Form

For modal-like centered content.

```css
Screen {
    align: center middle;
}

#dialog {
    width: 60;
    height: auto;
    max-height: 80%;
    border: tall $primary-background;
    padding: 1 2;
}
```

### Stacked Sections (Scrollable)

For long-form content with sections.

```css
VerticalScroll {
    height: 1fr;
}

.section {
    margin: 1 0;
    padding: 1;
    border: tall $primary-background;
}

.section-title {
    text-style: bold;
    color: $accent;
}
```

## Sizing

### Units

| Unit | Meaning | Example |
|------|---------|---------|
| (integer) | Fixed cells | `width: 30;` |
| `fr` | Fraction of remaining | `width: 1fr;` |
| `%` | Percentage of parent | `width: 50%;` |
| `auto` | Shrink to content | `height: auto;` |

### Common Patterns

```css
/* Fixed sidebar, flexible content */
#sidebar { width: 30; }
#content { width: 1fr; }

/* Equal columns */
.column { width: 1fr; }

/* 2:1 ratio */
#main { width: 2fr; }
#aside { width: 1fr; }

/* Constrained with max */
#form { width: 80; max-width: 90%; }
#panel { height: 1fr; min-height: 10; }
```

## Spacing

```css
/* Padding (inside border) */
padding: 1;           /* all sides */
padding: 1 2;         /* vertical horizontal */
padding: 1 2 1 2;     /* top right bottom left */

/* Margin (outside border) */
margin: 0 1;
margin: 1 0 0 0;      /* top only */
```

## Borders

```css
/* Border styles */
border: solid $primary;
border: tall $primary-background;
border: heavy $accent;
border: double $success;
border: round $warning;
border: dashed $error;
border: none;

/* Directional borders */
border-top: solid $primary;
border-right: tall $primary-background;
border-bottom: heavy $accent;
border-left: double $warning;
```

## Colors & Theming

### Design Tokens (Preferred)

Use design tokens for theme compatibility:

```css
/* Backgrounds */
background: $surface;
background: $primary-background;
background: $panel;

/* Text */
color: $text;
color: $text-muted;
color: $text-disabled;

/* Semantic */
color: $success;        /* green */
color: $warning;        /* yellow/orange */
color: $error;          /* red */
color: $accent;         /* theme accent */
color: $primary;        /* primary color */
color: $secondary;      /* secondary color */
```

### Named Colors

```css
color: red;
color: green;
color: blue;
color: yellow;
color: cyan;
color: magenta;
color: white;
color: black;
```

### Transparency

```css
background: $accent 30%;    /* 30% opacity */
background: red 50%;
```

## Text Styling

```css
text-style: bold;
text-style: italic;
text-style: underline;
text-style: dim;
text-style: reverse;
text-style: bold italic;      /* combine */
text-style: bold underline;

text-align: left;
text-align: center;
text-align: right;

content-align: center middle;  /* align content within widget */
```

## Docking

Pin widgets to edges. Docked widgets are removed from flow.

```css
#header { dock: top; height: 3; }
#footer { dock: bottom; height: 1; }
#sidebar { dock: left; width: 30; }
#panel { dock: right; width: 40; }
```

## Visibility & Display

```css
/* Hide but keep space */
.hidden { visibility: hidden; }

/* Remove from layout */
.gone { display: none; }

/* Overflow handling */
overflow-x: auto;    /* scroll if needed */
overflow-y: scroll;  /* always show scrollbar */
overflow: hidden;    /* clip content */
```

## Common UI Patterns

### Card Component

```css
.card {
    border: tall $primary-background;
    padding: 1 2;
    margin: 1;
    height: auto;
}

.card-title {
    text-style: bold;
    margin: 0 0 1 0;
}

.card-value {
    text-style: bold;
    color: $success;
    text-align: center;
}
```

### Toolbar

```css
#toolbar {
    dock: top;
    height: 3;
    layout: horizontal;
    padding: 0 1;
    background: $primary-background;
    align: left middle;
}

#toolbar Button {
    margin: 0 1;
}

#toolbar Input {
    width: 30;
}
```

### Panel with Title

```css
.panel {
    border: tall $primary-background;
    margin: 0 1;
}

.panel-title {
    dock: top;
    padding: 0 1;
    text-style: bold;
    background: $primary-background;
}
```

### Status Bar

```css
#status {
    dock: bottom;
    height: 1;
    padding: 0 1;
    background: $primary-background;
    color: $text-muted;
    layout: horizontal;
}

.status-item {
    width: auto;
    margin: 0 2 0 0;
}
```

### Form Layout

```css
.form-field {
    height: 3;
    layout: horizontal;
    align: left middle;
    margin: 0 0 0 1;
}

.form-field Label {
    width: 20;
    padding: 1 1 0 0;
}

.form-field Input {
    width: 1fr;
}
```

## Responsive Patterns

While TUIs don't have media queries, design for variable terminal sizes:

```css
/* Use fr units for flexible layouts */
#main { width: 1fr; }

/* Use min/max to prevent extremes */
#sidebar { width: 30; min-width: 20; max-width: 40; }
#content { width: 1fr; min-width: 40; }

/* Use percentage for proportional sizing */
#dialog { width: 80%; max-width: 100; }

/* Use auto height for content-driven sizing */
.card { height: auto; min-height: 5; }
```

## App Configuration

### Themes

```python
class MyApp(App):
    # Set default theme
    theme = "textual-dark"  # or "textual-light"

    def action_toggle_dark(self) -> None:
        self.theme = (
            "textual-light" if self.theme == "textual-dark"
            else "textual-dark"
        )
```

### Key Bindings

```python
class MyApp(App):
    BINDINGS = [
        ("q", "quit", "Quit"),
        ("d", "toggle_dark", "Dark/Light"),
        ("ctrl+s", "save", "Save"),
        Binding("escape", "cancel", "Cancel", show=False),
    ]
```

### Title and Subtitle

```python
class MyApp(App):
    TITLE = "My Application"
    SUB_TITLE = "v1.0.0"
```
