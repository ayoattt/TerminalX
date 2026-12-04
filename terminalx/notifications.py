from .colors import colorize


NOTIFICATION_TYPES = {
    "success": {
        "symbol": "✓",
        "color": "green",
        "title": "SUCCESS"
    },
    "warning": {
        "symbol": "⚠",
        "color": "yellow",
        "title": "WARNING"
    },
    "error": {
        "symbol": "✕",
        "color": "red",
        "title": "ERROR"
    },
    "info": {
        "symbol": "ℹ",
        "color": "cyan",
        "title": "INFO"
    }
}


def notify(message, notification_type="info", title=None, color=None):
    import builtins

    if notification_type not in NOTIFICATION_TYPES:
        raise ValueError(
            f"Unknown notification type: {notification_type}"
        )

    settings = NOTIFICATION_TYPES[notification_type]

    symbol = settings["symbol"]
    selected_color = color or settings["color"]
    selected_title = title or settings["title"]

    content = f"{symbol} {selected_title}: {message}"

    builtins.print(
        colorize(content, color=selected_color)
    )


def success(message, title=None):
    notify(message, "success", title)


def warning(message, title=None):
    notify(message, "warning", title)


def error(message, title=None):
    notify(message, "error", title)


def info(message, title=None):
    notify(message, "info", title)