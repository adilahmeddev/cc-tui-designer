---
name: design-tui
description: Design a terminal user interface and generate a runnable Textual mockup
argument-hint: "<description of the TUI to design>"
allowed-tools:
  - Read
  - Write
  - Glob
  - Bash
---

# TUI Design Command

Generate a runnable Textual (Python) TUI mockup based on the user's description.

## Instructions

1. **Parse the request**: Identify what kind of TUI the user wants — dashboard, form, file browser, data viewer, or something custom.

2. **Load design knowledge**: Read the TUI design skill resources for widget selection and layout patterns:
   - Consult `references/widget-catalog.md` for available widgets
   - Consult `references/css-patterns.md` for layout and styling patterns
   - Study the closest matching example in `examples/` as a starting point

3. **Design the layout**: Choose a layout pattern that fits the request:
   - Sidebar + content for navigation-heavy UIs
   - Grid for dashboards with multiple panels
   - Centered form for input-heavy UIs
   - Toolbar + content + status for app-style interfaces

4. **Generate the mockup**: Write a single standalone `.py` file that:
   - Uses Textual widgets and embedded CSS
   - Includes realistic sample data (never empty widgets)
   - Has `Header(show_clock=True)` and `Footer()`
   - Includes keybindings: at minimum `q` (quit) and `d` (toggle dark/light)
   - Uses design tokens (`$primary-background`, `$accent`, etc.) for theme compatibility
   - Has basic event handling for interactive elements

5. **Save the file**: Write to the user's current working directory with a descriptive name like `tui-mockup-<concept>.py`.

6. **Provide run instructions**: Tell the user how to run it:
   ```
   pip install textual
   python tui-mockup-<concept>.py
   ```

## Codebase-Aware Mode

Before generating, check if the user's project already uses a TUI framework:
- Look for `ratatui` / `cursive` in `Cargo.toml`
- Look for `bubbletea` / `lipgloss` in `go.mod`
- Look for `ink` / `blessed` in `package.json`
- Look for `urwid` in `requirements.txt`

If a framework is detected:
1. Generate the Textual mockup as usual (the visual prototype)
2. Also generate a `tui-mockup-<concept>-translation.md` file with a widget-by-widget mapping from the mockup to the native framework
3. Consult `references/framework-mappings.md` for the translation tables
4. Mention the translation guide in the output so the user knows it's there

## Tips

- When the user's description is vague, make design decisions and explain them. Favor common TUI patterns.
- Populate mockups with realistic-looking data that matches the domain (e.g., realistic filenames for a file browser, plausible metrics for a dashboard).
- Keep mockups under ~200 lines. The goal is a visual prototype, not a production app.
- Add a module docstring explaining what the mockup shows and how to run it.
