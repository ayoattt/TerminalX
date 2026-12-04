import builtins

from .colors import colorize


def menu(
    title,
    options,
    color="cyan",
    selected_color="green",
    numbered=True
):
    if not options:
        raise ValueError("Menu must contain at least one option.")

    builtins.print()
    builtins.print(colorize(title, color=color, bold=True))
    builtins.print()

    for index, option in enumerate(options, start=1):
        if numbered:
            label = f"  [{index}] {option}"
        else:
            label = f"  {option}"

        builtins.print(label)

    builtins.print()

    while True:
        try:
            choice = input("Select an option: ").strip()

            if not choice.isdigit():
                builtins.print(colorize("Enter a valid number.", color="red"))
                continue

            index = int(choice) - 1

            if 0 <= index < len(options):
                selected = options[index]
                builtins.print(
                    colorize(f"Selected: {selected}", color=selected_color)
                )
                return selected

            builtins.print(colorize("Option does not exist.", color="red"))

        except (KeyboardInterrupt, EOFError):
            builtins.print()
            return None