from .colors import colorize


def divider(
    title=None,
    width=60,
    char="─",
    color=None,
    align="center"
):
    if not isinstance(width, int) or isinstance(width, bool) or width < 1:
        raise ValueError("Width must be a positive integer")

    if not isinstance(char, str) or len(char) != 1:
        raise ValueError("Character must be exactly one character")

    if align not in ("left", "center", "right"):
        raise ValueError("Alignment must be left, center, or right")

    if title is None:
        result = char * width
    else:
        title = str(title)

        if len(title) > width:
            raise ValueError("Title cannot be longer than the divider width")

        remaining = width - len(title)

        if align == "left":
            left = 0
            right = remaining
        elif align == "right":
            left = remaining
            right = 0
        else:
            left = remaining // 2
            right = remaining - left

        result = char * left + title + char * right

    if color is not None:
        result = colorize(result, color=color)

    return result


def print_divider(title=None, **kwargs):
    import builtins

    builtins.print(divider(title, **kwargs))