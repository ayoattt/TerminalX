from .colors import colorize


BORDERS = {
    "rounded": {
        "top_left": "╭",
        "top_right": "╮",
        "bottom_left": "╰",
        "bottom_right": "╯",
        "horizontal": "─",
        "vertical": "│",
        "top_join": "┬",
        "bottom_join": "┴",
        "left_join": "├",
        "right_join": "┤",
        "middle_join": "┼"
    },
    "square": {
        "top_left": "┌",
        "top_right": "┐",
        "bottom_left": "└",
        "bottom_right": "┘",
        "horizontal": "─",
        "vertical": "│",
        "top_join": "┬",
        "bottom_join": "┴",
        "left_join": "├",
        "right_join": "┤",
        "middle_join": "┼"
    },
    "double": {
        "top_left": "╔",
        "top_right": "╗",
        "bottom_left": "╚",
        "bottom_right": "╝",
        "horizontal": "═",
        "vertical": "║",
        "top_join": "╦",
        "bottom_join": "╩",
        "left_join": "╠",
        "right_join": "╣",
        "middle_join": "╬"
    },
    "minimal": {
        "top_left": "",
        "top_right": "",
        "bottom_left": "",
        "bottom_right": "",
        "horizontal": "─",
        "vertical": " ",
        "top_join": " ",
        "bottom_join": " ",
        "left_join": " ",
        "right_join": " ",
        "middle_join": " "
    }
}


def table(
    headers,
    rows,
    border="rounded",
    align="left",
    color=None,
    header_color=None,
    padding=1
):
    if border not in BORDERS:
        raise ValueError(f"Unknown border style: {border}")

    if padding < 0:
        raise ValueError("Padding cannot be negative")

    headers = [str(item) for item in headers]
    rows = [[str(item) for item in row] for row in rows]

    if not headers:
        raise ValueError("At least one header is required")

    if any(len(row) != len(headers) for row in rows):
        raise ValueError("Every row must have the same number of columns as headers")

    if isinstance(align, str):
        alignments = [align] * len(headers)
    else:
        alignments = list(align)

    if len(alignments) != len(headers):
        raise ValueError("Alignment count must match the number of columns")

    if any(item not in ("left", "center", "right") for item in alignments):
        raise ValueError("Alignment must be left, center, or right")

    widths = []

    for index, header in enumerate(headers):
        longest = len(header)

        for row in rows:
            longest = max(longest, len(row[index]))

        widths.append(longest)

    style = BORDERS[border]

    def make_border(left, join, right):
        parts = []

        for width in widths:
            parts.append(style["horizontal"] * (width + padding * 2))

        return (
            left
            + join.join(parts)
            + right
        )

    def make_row(values, header=False):
        cells = []

        for index, value in enumerate(values):
            width = widths[index]
            alignment = alignments[index]

            if alignment == "center":
                value = value.center(width)
            elif alignment == "right":
                value = value.rjust(width)
            else:
                value = value.ljust(width)

            cells.append(" " * padding + value + " " * padding)

        result = style["vertical"] + style["vertical"].join(cells) + style["vertical"]

        if header and header_color:
            return colorize(result, color=header_color)

        if color:
            return colorize(result, color=color)

        return result

    lines = []

    if border != "minimal":
        lines.append(
            make_border(
                style["top_left"],
                style["top_join"],
                style["top_right"]
            )
        )

    lines.append(make_row(headers, header=True))

    if border != "minimal":
        lines.append(
            make_border(
                style["left_join"],
                style["middle_join"],
                style["right_join"]
            )
        )

    for row in rows:
        lines.append(make_row(row))

    if border != "minimal":
        lines.append(
            make_border(
                style["bottom_left"],
                style["bottom_join"],
                style["bottom_right"]
            )
        )

    return "\n".join(lines)


def print_table(headers, rows, **kwargs):
    import builtins

    builtins.print(table(headers, rows, **kwargs))