import builtins
import shutil
import textwrap

from .colors import colorize


BORDERS = {
    "single": ("┌", "┐", "└", "┘", "─", "│"),
    "double": ("╔", "╗", "╚", "╝", "═", "║"),
    "rounded": ("╭", "╮", "╰", "╯", "─", "│"),
    "heavy": ("┏", "┓", "┗", "┛", "━", "┃"),
    "ascii": ("+", "+", "+", "+", "-", "|")
}


def panel(
    content,
    title=None,
    width=50,
    padding=1,
    border="single",
    border_color="cyan",
    title_color="cyan",
    align="left",
    position="left",
    vertical="top"
):
    if border not in BORDERS:
        raise ValueError("Unknown border style.")

    if align not in ("left", "center", "right"):
        raise ValueError("Invalid content alignment.")

    if position not in ("left", "center", "right"):
        raise ValueError("Invalid panel position.")

    if vertical not in ("top", "middle", "bottom"):
        raise ValueError("Invalid vertical position.")

    if width < 10:
        raise ValueError("Panel width must be at least 10.")

    if padding < 0 or padding * 2 + 1 > width - 2:
        raise ValueError("Invalid panel padding.")

    tl, tr, bl, br, horizontal, vertical_char = BORDERS[border]

    inner_width = width - 2
    content_width = inner_width - padding * 2

    lines = []

    for line in str(content).splitlines() or [""]:
        lines.extend(
            textwrap.wrap(
                line,
                width=content_width,
                replace_whitespace=False,
                drop_whitespace=True
            ) or [""]
        )

    top_title = ""

    if title:
        top_title = f" {title} "

    available = inner_width - len(top_title)
    top_line = horizontal * max(0, available)

    if top_title:
        top_line = top_title + top_line

    top = tl + top_line + tr
    bottom = bl + horizontal * inner_width + br

    rendered = [top]

    for line in lines:
        if align == "center":
            formatted = line.center(content_width)
        elif align == "right":
            formatted = line.rjust(content_width)
        else:
            formatted = line.ljust(content_width)

        inside = " " * padding + formatted + " " * padding
        rendered.append(vertical_char + inside + vertical_char)

    rendered.append(bottom)

    terminal_width, terminal_height = shutil.get_terminal_size((80, 24))

    if width > terminal_width:
        raise ValueError("Panel is wider than the terminal.")

    if position == "center":
        left_padding = max(0, (terminal_width - width) // 2)
    elif position == "right":
        left_padding = max(0, terminal_width - width)
    else:
        left_padding = 0

    rendered = [" " * left_padding + line for line in rendered]

    if vertical == "middle":
        top_padding = max(0, (terminal_height - len(rendered)) // 2)
    elif vertical == "bottom":
        top_padding = max(0, terminal_height - len(rendered))
    else:
        top_padding = 0

    if title:
        rendered[0] = colorize(rendered[0], border_color)
        rendered[0] = rendered[0].replace(
            colorize(top_title, border_color),
            colorize(top_title, title_color)
        )
    else:
        rendered[0] = colorize(rendered[0], border_color)

    rendered[-1] = colorize(rendered[-1], border_color)

    for index in range(1, len(rendered) - 1):
        line = rendered[index]
        left = " " * left_padding + vertical_char
        right = vertical_char
        inner = line[len(left): -1]
        rendered[index] = (
            colorize(left, border_color)
            + inner
            + colorize(right, border_color)
        )

    builtins.print("\n" * top_padding + "\n".join(rendered))