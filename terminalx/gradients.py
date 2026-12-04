from .colors import parse_color


NAMED_RGB = {
    "black": (0, 0, 0),
    "red": (205, 49, 49),
    "green": (13, 188, 121),
    "yellow": (229, 229, 16),
    "blue": (36, 114, 200),
    "magenta": (188, 63, 188),
    "cyan": (17, 168, 205),
    "white": (229, 229, 229)
}


def _to_rgb(color):
    if isinstance(color, tuple):
        if len(color) != 3 or not all(
            isinstance(v, int) and not isinstance(v, bool)
            and 0 <= v <= 255 for v in color
        ):
            raise ValueError("RGB values must be integers from 0 to 255.")
        return color

    if isinstance(color, str):
        if color.lower() in NAMED_RGB:
            return NAMED_RGB[color.lower()]

        if color.startswith("#") and len(color) == 7:
            try:
                return tuple(
                    int(color[i:i + 2], 16)
                    for i in (1, 3, 5)
                )
            except ValueError:
                raise ValueError("Invalid HEX color.") from None

    raise ValueError(f"Unsupported color: {color}")


def hex_to_rgb(value):
    if not isinstance(value, str) or len(value) != 7 or not value.startswith("#"):
        raise ValueError("Expected a HEX color in the format #RRGGBB.")

    try:
        return _to_rgb(value)
    except ValueError:
        raise ValueError("Invalid HEX color.") from None


def rgb_to_hex(rgb):
    r, g, b = _to_rgb(rgb)
    return f"#{r:02X}{g:02X}{b:02X}"


def color_blend(start, end, amount=0.5):
    if not isinstance(amount, (int, float)) or isinstance(amount, bool):
        raise ValueError("Amount must be a number.")

    if not 0 <= amount <= 1:
        raise ValueError("Amount must be between 0 and 1.")

    start_rgb = _to_rgb(start)
    end_rgb = _to_rgb(end)

    result = tuple(
        round(a + (b - a) * amount)
        for a, b in zip(start_rgb, end_rgb)
    )

    return result


def _gradient_colors(text, stops):
    if not stops:
        raise ValueError("At least one gradient color is required.")

    rgb_stops = [_to_rgb(color) for color in stops]

    if not text:
        return ""

    positions = [
        index for index, char in enumerate(text)
        if char != "\n"
    ]

    if not positions:
        return text

    if len(rgb_stops) == 1:
        rgb_stops = [rgb_stops[0], rgb_stops[0]]

    result = []
    visible_index = 0
    total = len(positions)

    for char in text:
        if char == "\n":
            result.append("\n")
            continue

        progress = visible_index / max(total - 1, 1)
        segment = progress * (len(rgb_stops) - 1)
        segment_index = min(int(segment), len(rgb_stops) - 2)
        local_progress = segment - segment_index

        start = rgb_stops[segment_index]
        end = rgb_stops[segment_index + 1]

        rgb = tuple(
            round(a + (b - a) * local_progress)
            for a, b in zip(start, end)
        )

        result.append(parse_color(rgb) + char)
        visible_index += 1

    return "".join(result) + "\033[0m"


def gradient_text(text, start, end=None):
    stops = start if isinstance(start, list) and end is None else [start, end]

    if end is None and not isinstance(start, list):
        raise ValueError("Provide an end color or a list of colors.")

    return _gradient_colors(str(text), stops)


def rainbow(text):
    return _gradient_colors(
        str(text),
        [
            "#FF0000",
            "#FF8800",
            "#FFFF00",
            "#00FF00",
            "#00FFFF",
            "#0000FF",
            "#8800FF"
        ]
    )


def gradient(text, start, end=None):
    import builtins

    builtins.print(gradient_text(text, start, end))