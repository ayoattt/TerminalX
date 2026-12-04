from .colors import colorize


def prompt(
    message,
    default=None,
    required=False,
    color=None
):
    import builtins

    if color is not None:
        message = colorize(message, color=color)

    while True:
        suffix = f" [{default}]" if default is not None else ""
        answer = builtins.input(f"{message}{suffix}: ").strip()

        if not answer and default is not None:
            return str(default)

        if not answer and required:
            builtins.print(colorize("This field is required.", color="red"))
            continue

        return answer


def confirm(message, default=True, color=None):
    import builtins

    if not isinstance(default, bool):
        raise ValueError("Default must be True or False")

    if color is not None:
        message = colorize(message, color=color)

    hint = "[Y/n]" if default else "[y/N]"

    while True:
        answer = builtins.input(f"{message} {hint}: ").strip().lower()

        if not answer:
            return default

        if answer in ("y", "yes"):
            return True

        if answer in ("n", "no"):
            return False

        builtins.print(
            colorize("Please enter yes or no.", color="red")
        )


def select(message, choices, color=None):
    import builtins

    choices = list(choices)

    if not choices:
        raise ValueError("Choices cannot be empty")

    if color is not None:
        message = colorize(message, color=color)

    builtins.print(message)

    for index, choice in enumerate(choices, start=1):
        builtins.print(f"  {index}. {choice}")

    while True:
        answer = builtins.input("Enter your choice: ").strip()

        try:
            selected = int(answer)
        except ValueError:
            builtins.print(
                colorize("Please enter a valid number.", color="red")
            )
            continue

        if 1 <= selected <= len(choices):
            return choices[selected - 1]

        builtins.print(
            colorize(
                f"Please choose a number between 1 and {len(choices)}.",
                color="red"
            )
        )