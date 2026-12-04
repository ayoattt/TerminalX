import os
import time
import threading

from .colors import colorize


class Dashboard:
    def __init__(
        self,
        title="TERMINALX DASHBOARD",
        refresh_rate=1,
        color="cyan",
        border_color="blue",
        width=70
    ):
        if refresh_rate <= 0:
            raise ValueError("Refresh rate must be greater than zero")

        if width < 20:
            raise ValueError("Dashboard width must be at least 20")

        self.title = str(title)
        self.refresh_rate = refresh_rate
        self.color = color
        self.border_color = border_color
        self.width = width
        self.panels = []
        self._stop_event = threading.Event()

    def add_panel(self, title, content, color=None):
        self.panels.append({
            "title": str(title),
            "content": content,
            "color": color
        })

    def update_panel(self, title, content):
        for panel in self.panels:
            if panel["title"] == title:
                panel["content"] = content
                return

        raise ValueError(f"Panel not found: {title}")

    def remove_panel(self, title):
        for index, panel in enumerate(self.panels):
            if panel["title"] == title:
                self.panels.pop(index)
                return

        raise ValueError(f"Panel not found: {title}")

    def clear_panels(self):
        self.panels.clear()

    def _get_content(self, content):
        if callable(content):
            content = content()

        return str(content).splitlines() or [""]

    def _render_panel(self, panel):
        inner_width = self.width - 4
        content = self._get_content(panel["content"])
        title = panel["title"]
        border_color = panel["color"] or self.border_color

        if len(title) > inner_width:
            title = title[:inner_width]

        lines = []

        top = "┌─ " + title + " " + "─" * max(
            0, inner_width - len(title) - 1
        ) + "┐"

        lines.append(colorize(top, color=border_color))

        for line in content:
            while len(line) > inner_width:
                part = line[:inner_width]
                lines.append(
                    colorize("│ ", color=border_color)
                    + part
                    + colorize(" │", color=border_color)
                )
                line = line[inner_width:]

            lines.append(
                colorize("│ ", color=border_color)
                + line
                + " " * (inner_width - len(line))
                + colorize(" │", color=border_color)
            )

        bottom = "└" + "─" * (self.width - 2) + "┘"
        lines.append(colorize(bottom, color=border_color))

        return lines

    def render(self, clear=True):
        if clear:
            os.system("cls" if os.name == "nt" else "clear")

        print()
        print(
            colorize(
                "╔" + "═" * (self.width - 2) + "╗",
                color=self.color
            )
        )

        title = self.title.center(self.width - 2)

        print(
            colorize("║", color=self.color)
            + colorize(title, color=self.color, bold=True)
            + colorize("║", color=self.color)
        )

        print(
            colorize(
                "╚" + "═" * (self.width - 2) + "╝",
                color=self.color
            )
        )

        print()

        for index, panel in enumerate(self.panels):
            for line in self._render_panel(panel):
                print(line)

            if index < len(self.panels) - 1:
                print()

        print()

    def run(self):
        self._stop_event.clear()

        try:
            while not self._stop_event.is_set():
                self.render()
                self._stop_event.wait(self.refresh_rate)

        except KeyboardInterrupt:
            self.stop()

        finally:
            print()

    def stop(self):
        self._stop_event.set()