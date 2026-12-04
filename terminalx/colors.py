COLORS = {
    "black": 0,
    "red": 1,
    "green": 2,
    "yellow": 3,
    "blue": 4,
    "magenta": 5,
    "cyan": 6,
    "white": 7,
}


STYLES = {
    "bold": "\033[1m",
    "dim": "\033[2m",
    "italic": "\033[3m",
    "underline": "\033[4m",
    "blink": "\033[5m",
    "reverse": "\033[7m",
    "hidden": "\033[8m",
    "strikethrough": "\033[9m",
}


def parse_color(color, background=False):
    offset = 48 if background else 38

    if isinstance(color, str) and color.lower() in COLORS:
        code = COLORS[color.lower()]
        return f"\033[{(40 if background else 30) + code}m"

    if isinstance(color, str) and color.startswith("#"):
        value = color[1:]

        if len(value) != 6:
            raise ValueError("HEX colors must contain 6 digits.")

        try:
            r, g, b = (
                int(value[0:2], 16),
                int(value[2:4], 16),
                int(value[4:6], 16)
            )
        except ValueError:
            raise ValueError("Invalid HEX color.") from None

    elif isinstance(color, tuple) and len(color) == 3:
        r, g, b = color

        if not all(
            isinstance(v, int) and not isinstance(v, bool)
            and 0 <= v <= 255
            for v in (r, g, b)
        ):
            raise ValueError("RGB values must be integers from 0 to 255.")

    else:
        raise ValueError(f"Unsupported color: {color}")

    return f"\033[{offset};2;{r};{g};{b}m"


def colorize(
    text,
    color=None,
    background=None,
    bold=False,
    italic=False,
    underline=False,
    dim=False,
    blink=False,
    reverse=False,
    hidden=False,
    strikethrough=False
):
    result = ""

    if color is not None:
        result += parse_color(color)

    if background is not None:
        result += parse_color(background, background=True)

    selected_styles = {
        "bold": bold,
        "italic": italic,
        "underline": underline,
        "dim": dim,
        "blink": blink,
        "reverse": reverse,
        "hidden": hidden,
        "strikethrough": strikethrough
    }

    for style, enabled in selected_styles.items():
        if enabled:
            result += STYLES[style]

    return result + str(text) + "\033[0m"