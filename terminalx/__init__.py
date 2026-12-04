import builtins

from .colors import colorize, parse_color
from .panels import panel
from .menus import menu
from .tables import table, print_table
from .notifications import (
    notify,
    success,
    warning as notification_warning,
    error as notification_error,
    info as notification_info
)
from .dividers import divider, print_divider
from .prompts import prompt, confirm, select
from .dashboard import Dashboard

from .gradients import (
    gradient,
    gradient_text,
    rainbow,
    color_blend,
    hex_to_rgb,
    rgb_to_hex
)

from .logger import (
    log,
    debug,
    info,
    warning,
    error,
    critical,
    set_level,
    set_log_file,
    disable_logging,
    enable_logging
)

from .fonts import banner, print_banner, available_fonts
from .progress import progress
from .animations import spinner, typewrite, live

__version__ = "1.0.0"


def print(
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
    builtins.print(
        colorize(
            text,
            color=color,
            background=background,
            bold=bold,
            italic=italic,
            underline=underline,
            dim=dim,
            blink=blink,
            reverse=reverse,
            hidden=hidden,
            strikethrough=strikethrough
        )
    )