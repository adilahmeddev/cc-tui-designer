"""TUI Mockup: Log Viewer

A log viewer with filtering, search, and level highlighting.
Run: pip install textual && python log-viewer.py
"""

from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import Header, Footer, Static, Input, RichLog, Select, Switch, Label
from textual.binding import Binding
from rich.text import Text


SAMPLE_LOGS = [
    ("2024-01-15 10:23:01", "INFO", "app.server", "Server started on port 8080"),
    ("2024-01-15 10:23:02", "INFO", "app.db", "Database connection pool initialized"),
    ("2024-01-15 10:23:05", "DEBUG", "app.auth", "Loading JWT signing keys"),
    ("2024-01-15 10:23:08", "INFO", "app.server", "Health check endpoint ready"),
    ("2024-01-15 10:24:12", "INFO", "app.api", "GET /api/users - 200 (42ms)"),
    ("2024-01-15 10:24:15", "WARN", "app.cache", "Cache miss ratio above threshold: 34%"),
    ("2024-01-15 10:24:18", "INFO", "app.api", "POST /api/orders - 201 (128ms)"),
    ("2024-01-15 10:24:22", "DEBUG", "app.db", "Query executed: SELECT * FROM users (12ms)"),
    ("2024-01-15 10:24:30", "ERROR", "app.api", "GET /api/reports - 500 Internal Server Error"),
    ("2024-01-15 10:24:30", "ERROR", "app.api", "  TypeError: Cannot read property 'map' of undefined"),
    ("2024-01-15 10:24:30", "ERROR", "app.api", "    at ReportService.generate (report.js:45)"),
    ("2024-01-15 10:24:31", "WARN", "app.monitor", "Response time P99 exceeded 500ms"),
    ("2024-01-15 10:24:35", "INFO", "app.api", "GET /api/users/123 - 200 (18ms)"),
    ("2024-01-15 10:24:40", "INFO", "app.ws", "WebSocket connection opened (client: 10.0.1.42)"),
    ("2024-01-15 10:24:45", "DEBUG", "app.auth", "Token refresh for user_id=123"),
    ("2024-01-15 10:25:01", "INFO", "app.cron", "Scheduled job 'cleanup' started"),
    ("2024-01-15 10:25:05", "WARN", "app.disk", "Disk usage at 82% on /var/log"),
    ("2024-01-15 10:25:10", "INFO", "app.cron", "Scheduled job 'cleanup' completed (4.2s)"),
    ("2024-01-15 10:25:15", "CRITICAL", "app.db", "Connection pool exhausted - all 20 connections in use"),
    ("2024-01-15 10:25:16", "ERROR", "app.api", "POST /api/orders - 503 Service Unavailable"),
    ("2024-01-15 10:25:20", "INFO", "app.db", "Connection pool recovered (18/20 available)"),
    ("2024-01-15 10:25:25", "INFO", "app.api", "GET /api/health - 200 (2ms)"),
]

LEVEL_STYLES = {
    "DEBUG": "dim",
    "INFO": "green",
    "WARN": "yellow bold",
    "ERROR": "red bold",
    "CRITICAL": "red bold reverse",
}


class LogViewerApp(App):
    CSS = """
    #toolbar {
        dock: top;
        height: 3;
        layout: horizontal;
        padding: 0 1;
        background: $primary-background;
        align: left middle;
    }

    #toolbar Label {
        padding: 1 1 0 0;
    }

    #search-input {
        width: 30;
        margin: 0 2 0 0;
    }

    #level-select {
        width: 20;
        margin: 0 2 0 0;
    }

    #autoscroll-label {
        padding: 1 1 0 0;
    }

    RichLog {
        height: 1fr;
        border: tall $primary-background;
        margin: 0 1;
    }

    #stats-bar {
        dock: bottom;
        height: 1;
        layout: horizontal;
        padding: 0 1;
        background: $primary-background;
    }

    .stat-item {
        width: auto;
        margin: 0 2 0 0;
    }
    """

    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("d", "toggle_dark", "Dark/Light"),
        Binding("c", "clear_log", "Clear"),
        Binding("/", "focus_search", "Search"),
    ]

    current_filter: str = ""
    current_level: str = "ALL"

    def compose(self) -> ComposeResult:
        yield Header()
        with Horizontal(id="toolbar"):
            yield Label("Search:")
            yield Input(placeholder="Filter logs...", id="search-input")
            yield Label("Level:")
            yield Select(
                [("All Levels", "ALL"), ("Debug", "DEBUG"), ("Info", "INFO"),
                 ("Warning", "WARN"), ("Error", "ERROR"), ("Critical", "CRITICAL")],
                value="ALL",
                id="level-select",
            )
            yield Label("Auto-scroll:", id="autoscroll-label")
            yield Switch(value=True, id="autoscroll")
        yield RichLog(highlight=True, markup=True)
        with Horizontal(id="stats-bar"):
            yield Static("", id="total-stat", classes="stat-item")
            yield Static("", id="error-stat", classes="stat-item")
            yield Static("", id="warn-stat", classes="stat-item")
        yield Footer()

    def on_mount(self) -> None:
        self._render_logs()

    def _render_logs(self) -> None:
        log_widget = self.query_one(RichLog)
        log_widget.clear()

        shown = 0
        errors = 0
        warns = 0

        for timestamp, level, source, message in SAMPLE_LOGS:
            if self.current_level != "ALL" and level != self.current_level:
                continue
            full_line = f"{timestamp} {level} {source} {message}"
            if self.current_filter and self.current_filter.lower() not in full_line.lower():
                continue

            style = LEVEL_STYLES.get(level, "")
            text = Text()
            text.append(f"{timestamp} ", style="dim")
            text.append(f"{level:<8} ", style=style)
            text.append(f"{source:<16} ", style="cyan")
            text.append(message)
            log_widget.write(text)
            shown += 1
            if level == "ERROR" or level == "CRITICAL":
                errors += 1
            if level == "WARN":
                warns += 1

        self.query_one("#total-stat", Static).update(f"Showing: {shown}/{len(SAMPLE_LOGS)}")
        self.query_one("#error-stat", Static).update(f"Errors: {errors}")
        self.query_one("#warn-stat", Static).update(f"Warnings: {warns}")

    def on_input_changed(self, event: Input.Changed) -> None:
        if event.input.id == "search-input":
            self.current_filter = event.value
            self._render_logs()

    def on_select_changed(self, event: Select.Changed) -> None:
        if event.select.id == "level-select":
            self.current_level = str(event.value)
            self._render_logs()

    def on_switch_changed(self, event: Switch.Changed) -> None:
        if event.switch.id == "autoscroll":
            self.query_one(RichLog).auto_scroll = event.value

    def action_toggle_dark(self) -> None:
        self.theme = "textual-light" if self.theme == "textual-dark" else "textual-dark"

    def action_clear_log(self) -> None:
        self.query_one(RichLog).clear()

    def action_focus_search(self) -> None:
        self.query_one("#search-input", Input).focus()


if __name__ == "__main__":
    LogViewerApp().run()
