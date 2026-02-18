"""TUI Mockup: Settings Form

A settings/configuration form with various input widgets.
Run: pip install textual && python form.py
"""

from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical, VerticalScroll, Center
from textual.widgets import (
    Header, Footer, Static, Input, Button, Switch, Select,
    RadioButton, RadioSet, Label, Rule, Checkbox,
)
from textual.binding import Binding


class FormSection(Vertical):
    """A labeled section within the form."""

    def __init__(self, title: str, *children, **kwargs) -> None:
        self.title = title
        super().__init__(*children, **kwargs)

    def compose(self) -> ComposeResult:
        yield Static(self.title, classes="section-title")
        yield Rule(line_style="heavy")


class FormField(Horizontal):
    """A label + widget pair."""
    pass


class SettingsApp(App):
    CSS = """
    Screen {
        align: center middle;
    }

    #form-container {
        width: 80;
        max-height: 90%;
        border: tall $primary-background;
        padding: 1 2;
    }

    #form-title {
        text-align: center;
        text-style: bold;
        padding: 1 0;
    }

    FormSection {
        margin: 1 0 0 0;
    }

    .section-title {
        text-style: bold;
        color: $accent;
        padding: 0 0 0 0;
    }

    FormField {
        height: 3;
        align: left middle;
        margin: 0 0 0 1;
    }

    FormField Label {
        width: 24;
        padding: 1 1 0 0;
    }

    FormField Input {
        width: 1fr;
    }

    FormField Select {
        width: 1fr;
    }

    FormField Switch {
        margin: 0 1;
    }

    #radio-field {
        height: auto;
        margin: 0 0 0 1;
    }

    #radio-field Label {
        width: 24;
        padding: 1 1 0 0;
    }

    RadioSet {
        width: 1fr;
        height: auto;
    }

    #checkbox-group {
        margin: 0 0 0 26;
        height: auto;
    }

    #button-bar {
        height: 3;
        align: right middle;
        margin: 1 0 0 0;
        padding: 0 1;
    }

    #button-bar Button {
        margin: 0 1;
    }

    #status-bar {
        dock: bottom;
        height: 1;
        padding: 0 1;
        background: $primary-background;
    }
    """

    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("d", "toggle_dark", "Dark/Light"),
    ]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        with Center():
            with VerticalScroll(id="form-container"):
                yield Static("Application Settings", id="form-title")

                yield FormSection("General")
                with FormField():
                    yield Label("Display Name")
                    yield Input(placeholder="Enter your name", id="name-input")
                with FormField():
                    yield Label("Email")
                    yield Input(placeholder="user@example.com", id="email-input")
                with FormField():
                    yield Label("Language")
                    yield Select(
                        [("English", "en"), ("Spanish", "es"), ("French", "fr"),
                         ("German", "de"), ("Japanese", "ja")],
                        value="en",
                    )

                yield FormSection("Appearance")
                with FormField():
                    yield Label("Dark Mode")
                    yield Switch(value=True, id="dark-switch")
                with FormField():
                    yield Label("Font Size")
                    yield Select(
                        [("Small (12px)", "12"), ("Medium (14px)", "14"),
                         ("Large (16px)", "16"), ("Extra Large (18px)", "18")],
                        value="14",
                    )
                with Horizontal(id="radio-field"):
                    yield Label("Theme")
                    with RadioSet(id="theme-radio"):
                        yield RadioButton("Default", value=True)
                        yield RadioButton("Ocean")
                        yield RadioButton("Forest")
                        yield RadioButton("Sunset")

                yield FormSection("Notifications")
                with FormField():
                    yield Label("Enable Notifications")
                    yield Switch(value=True)
                with Vertical(id="checkbox-group"):
                    yield Checkbox("Email notifications", value=True)
                    yield Checkbox("Push notifications", value=True)
                    yield Checkbox("SMS notifications")
                    yield Checkbox("Weekly digest", value=True)

                yield Rule()
                with Horizontal(id="button-bar"):
                    yield Button("Cancel", variant="default", id="cancel-btn")
                    yield Button("Reset", variant="warning", id="reset-btn")
                    yield Button("Save", variant="success", id="save-btn")

        yield Static("Ready", id="status-bar")
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        status = self.query_one("#status-bar", Static)
        if event.button.id == "save-btn":
            status.update("Settings saved successfully!")
        elif event.button.id == "reset-btn":
            status.update("Settings reset to defaults")
        elif event.button.id == "cancel-btn":
            status.update("Changes discarded")

    def on_switch_changed(self, event: Switch.Changed) -> None:
        if event.switch.id == "dark-switch":
            self.theme = "textual-dark" if event.value else "textual-light"

    def action_toggle_dark(self) -> None:
        self.theme = "textual-light" if self.theme == "textual-dark" else "textual-dark"


if __name__ == "__main__":
    SettingsApp().run()
