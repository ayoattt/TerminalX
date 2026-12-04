import pyfiglet

from .colors import colorize


def banner(text, font="standard", color=None):
    try:
        rendered = pyfiglet.figlet_format(
            str(text),
            font=font
        )
    except pyfiglet.FontNotFound:
        raise ValueError(f"Unknown font: {font}") from None

    if color is not None:
        rendered = colorize(rendered, color=color)

    return rendered


def available_fonts():
    return sorted(pyfiglet.FigletFont.getFonts())


def print_banner(text, font="standard", color=None):
    import builtins

    builtins.print(banner(text, font, color))