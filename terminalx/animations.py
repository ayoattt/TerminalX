import sys
import time
import threading

from .colors import colorize


SPINNER_STYLES = {
    "dots": ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"],
    "line": ["|", "/", "-", "\\"],
    "circle": ["◐", "◓", "◑", "◒"],
    "square": ["◰", "◳", "◲", "◱"],
    "arrow": ["←", "↖", "↑", "↗", "→", "↘", "↓", "↙"]
}


class Spinner:

    def __init__(self, message="Loading...", style="dots", color="cyan", interval=0.1):
        if style not in SPINNER_STYLES:
            raise ValueError(f"Unknown spinner style: {style}")

        if interval <= 0:
            raise ValueError("Interval must be greater than zero.")

        self.message = message
        self.frames = SPINNER_STYLES[style]
        self.color = color
        self.interval = interval
        self.running = threading.Event()
        self.thread = None

    def _animate(self):
        index = 0

        while self.running.is_set():
            frame = self.frames[index % len(self.frames)]

            output = f"\r{colorize(frame, color=self.color)} {self.message}"

            sys.stdout.write(output)
            sys.stdout.flush()

            index += 1
            time.sleep(self.interval)

    def start(self):
        if self.thread is not None and self.thread.is_alive():
            return self

        self.running.set()
        self.thread = threading.Thread(
            target=self._animate,
            daemon=True
        )
        self.thread.start()

        return self

    def stop(self, message=None, color="green"):
        self.running.clear()

        if self.thread is not None:
            self.thread.join()

        sys.stdout.write("\r\033[2K")

        if message:
            sys.stdout.write(colorize(message, color=color))

        sys.stdout.write("\n")
        sys.stdout.flush()

    def __enter__(self):
        return self.start()

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is None:
            self.stop("Completed!", "green")
        else:
            self.stop("Failed!", "red")

        return False


def spinner(message="Loading...", style="dots", color="cyan", interval=0.1):
    return Spinner(message, style, color, interval)


def typewrite(text, delay=0.04, color=None):
    if delay < 0:
        raise ValueError("Delay cannot be negative.")

    for character in str(text):
        if color:
            sys.stdout.write(colorize(character, color=color))
        else:
            sys.stdout.write(character)

        sys.stdout.flush()
        time.sleep(delay)

    sys.stdout.write("\n")
    sys.stdout.flush()


def live(text, color=None):
    output = str(text)

    if color:
        output = colorize(output, color=color)

    sys.stdout.write("\r\033[2K" + output)
    sys.stdout.flush()