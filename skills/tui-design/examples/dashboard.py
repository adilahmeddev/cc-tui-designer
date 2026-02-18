"""TUI Mockup: System Dashboard

A monitoring dashboard with header stats, a log panel, and a process table.
Run: pip install textual && python dashboard.py
"""

from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical, Container
from textual.widgets import Header, Footer, Static, DataTable, Log, Rule
from textual.reactive import reactive


class StatCard(Static):
    """A card displaying a single statistic."""

    def __init__(self, label: str, value: str, trend: str = "") -> None:
        self.label = label
        self.value = value
        self.trend = trend
        super().__init__()

    def compose(self) -> ComposeResult:
        yield Static(self.label, classes="stat-label")
        yield Static(self.value, classes="stat-value")
        if self.trend:
            yield Static(self.trend, classes="stat-trend")


class DashboardApp(App):
    CSS = """
    Screen {
        layout: grid;
        grid-size: 1;
        grid-rows: auto 1fr 1fr;
    }

    #stats-bar {
        height: 5;
        layout: horizontal;
        padding: 0 1;
    }

    StatCard {
        width: 1fr;
        height: 100%;
        content-align: center middle;
        border: tall $primary-background;
        margin: 0 1;
    }

    .stat-label {
        text-style: dim;
        text-align: center;
    }

    .stat-value {
        text-style: bold;
        text-align: center;
        color: $success;
    }

    .stat-trend {
        text-align: center;
        color: $warning;
    }

    #main-panels {
        layout: horizontal;
        height: 1fr;
    }

    #log-panel {
        width: 1fr;
        border: tall $primary-background;
        margin: 0 1;
    }

    #log-panel Static {
        dock: top;
        padding: 0 1;
        text-style: bold;
        background: $primary-background;
    }

    #process-table {
        width: 2fr;
        border: tall $primary-background;
        margin: 0 1;
    }

    #process-table Static {
        dock: top;
        padding: 0 1;
        text-style: bold;
        background: $primary-background;
    }
    """

    BINDINGS = [
        ("q", "quit", "Quit"),
        ("d", "toggle_dark", "Dark/Light"),
        ("r", "refresh", "Refresh"),
    ]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        with Horizontal(id="stats-bar"):
            yield StatCard("CPU Usage", "47%", "^ 3%")
            yield StatCard("Memory", "8.2 / 16 GB", "")
            yield StatCard("Disk I/O", "124 MB/s", "v 12%")
            yield StatCard("Network", "2.4 Gbps", "^ 8%")
            yield StatCard("Uptime", "14d 7h 32m", "")
        with Horizontal(id="main-panels"):
            with Container(id="log-panel"):
                yield Static("System Log")
                yield Log(auto_scroll=True)
            with Container(id="process-table"):
                yield Static("Processes")
                yield DataTable()

    def on_mount(self) -> None:
        table = self.query_one(DataTable)
        table.add_columns("PID", "Name", "CPU%", "Mem%", "Status")
        table.add_rows([
            ("1024", "python3", "12.4", "3.2", "Running"),
            ("2048", "node", "8.7", "5.1", "Running"),
            ("3072", "postgres", "3.2", "12.8", "Running"),
            ("4096", "nginx", "1.1", "0.8", "Running"),
            ("5120", "redis-server", "0.5", "2.4", "Sleeping"),
            ("6144", "docker", "6.3", "8.9", "Running"),
            ("7168", "ssh-agent", "0.0", "0.1", "Sleeping"),
            ("8192", "cron", "0.1", "0.2", "Sleeping"),
        ])

        log = self.query_one(Log)
        log.write_line("[INFO]  System started successfully")
        log.write_line("[INFO]  Database connection pool initialized (8 connections)")
        log.write_line("[WARN]  Disk usage on /var/log approaching 80%")
        log.write_line("[INFO]  Scheduled backup completed (2.4 GB)")
        log.write_line("[INFO]  SSL certificate renewal: 23 days remaining")
        log.write_line("[ERROR] Connection timeout to upstream-api-3 (retry 1/3)")
        log.write_line("[INFO]  Connection restored to upstream-api-3")
        log.write_line("[INFO]  Cache hit ratio: 94.2%")

    def action_toggle_dark(self) -> None:
        self.theme = "textual-light" if self.theme == "textual-dark" else "textual-dark"

    def action_refresh(self) -> None:
        log = self.query_one(Log)
        log.write_line("[INFO]  Dashboard refreshed")


if __name__ == "__main__":
    DashboardApp().run()
