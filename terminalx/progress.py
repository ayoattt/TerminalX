import sys

from .colors import colorize


def progress(
    current,
    total=100,
    width=30,
    label="Progress",
    color="green",
    show_percentage=True
):
    if not isinstance(current, (int, float)) or isinstance(current, bool):
        raise ValueError("Current must be a number.")

    if not isinstance(total, (int, float)) or isinstance(total, bool):
        raise ValueError("Total must be a number.")

    if total <= 0:
        raise ValueError("Total must be greater than zero.")

    if not isinstance(width, int) or isinstance(width, bool) or width < 1:
        raise ValueError("Width must be a positive integer.")

    percentage = max(0, min(current / total, 1))
    filled = round(width * percentage)

    bar = "█" * filled + "░" * (width - filled)

    output = (
        f"\r{label}: "
        f"{colorize(bar, color=color)}"
    )

    if show_percentage:
        output += f" {percentage * 100:6.2f}%"

    sys.stdout.write(output)
    sys.stdout.flush()

    if percentage >= 1:
        sys.stdout.write("\n")
        sys.stdout.flush()