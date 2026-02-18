"""TUI Mockup: File Browser

A two-panel file browser with directory tree and file preview.
Run: pip install textual && python file-browser.py
"""

from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Header, Footer, Static, DirectoryTree, TextArea
from textual.binding import Binding
from pathlib import Path


class FilePreview(TextArea):
    """Read-only text area for previewing file contents."""

    def __init__(self) -> None:
        super().__init__(read_only=True, language="python")
        self.show_line_numbers = True


class StatusLine(Static):
    """Bottom status line showing current selection info."""
    pass


class FileBrowserApp(App):
    CSS = """
    Screen {
        layout: horizontal;
    }

    #sidebar {
        width: 30;
        border-right: tall $primary-background;
    }

    #sidebar-title {
        dock: top;
        padding: 0 1;
        text-style: bold;
        background: $primary-background;
        width: 100%;
    }

    DirectoryTree {
        width: 100%;
    }

    #main-content {
        width: 1fr;
    }

    #preview-title {
        dock: top;
        padding: 0 1;
        text-style: bold;
        background: $primary-background;
    }

    FilePreview {
        height: 1fr;
    }

    StatusLine {
        dock: bottom;
        height: 1;
        padding: 0 1;
        background: $primary-background;
        color: $text-muted;
    }
    """

    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("d", "toggle_dark", "Dark/Light"),
        Binding("h", "toggle_hidden", "Hidden Files"),
    ]

    show_hidden: bool = False

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        with Horizontal():
            with Vertical(id="sidebar"):
                yield Static("Explorer", id="sidebar-title")
                yield DirectoryTree(Path.home())
            with Vertical(id="main-content"):
                yield Static("Preview", id="preview-title")
                yield FilePreview()
        yield StatusLine("Select a file to preview")
        yield Footer()

    def on_directory_tree_file_selected(self, event: DirectoryTree.FileSelected) -> None:
        path = event.path
        preview = self.query_one(FilePreview)
        status = self.query_one(StatusLine)

        try:
            content = path.read_text(errors="replace")
            if len(content) > 50_000:
                content = content[:50_000] + "\n\n... (truncated)"
            preview.text = content

            suffix = path.suffix.lstrip(".")
            lang_map = {
                "py": "python", "js": "javascript", "ts": "javascript",
                "rs": "rust", "go": "go", "md": "markdown",
                "json": "json", "yaml": "yaml", "yml": "yaml",
                "toml": "toml", "sh": "bash", "bash": "bash",
                "css": "css", "html": "html", "sql": "sql",
            }
            preview.language = lang_map.get(suffix, None)

            size = path.stat().st_size
            if size < 1024:
                size_str = f"{size} B"
            elif size < 1024 * 1024:
                size_str = f"{size / 1024:.1f} KB"
            else:
                size_str = f"{size / (1024 * 1024):.1f} MB"

            status.update(f"{path.name}  |  {size_str}  |  {suffix or 'no ext'}")
        except Exception as e:
            preview.text = f"Cannot preview: {e}"
            status.update(f"{path.name}  |  Error reading file")

    def action_toggle_dark(self) -> None:
        self.theme = "textual-light" if self.theme == "textual-dark" else "textual-dark"

    def action_toggle_hidden(self) -> None:
        self.show_hidden = not self.show_hidden
        tree = self.query_one(DirectoryTree)
        tree.show_hidden = self.show_hidden
        tree.reload()


if __name__ == "__main__":
    FileBrowserApp().run()
