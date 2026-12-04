import logging as _logging

from .colors import colorize


LOGGER_NAME = "TerminalX"

LEVELS = {
    "DEBUG": _logging.DEBUG,
    "INFO": _logging.INFO,
    "WARNING": _logging.WARNING,
    "ERROR": _logging.ERROR,
    "CRITICAL": _logging.CRITICAL
}

LEVEL_COLORS = {
    "DEBUG": "dim",
    "INFO": "cyan",
    "WARNING": "yellow",
    "ERROR": "red",
    "CRITICAL": "magenta"
}


class ColoredFormatter(_logging.Formatter):
    def format(self, record):
        message = super().format(record)
        level = record.levelname

        return colorize(
            message,
            color=LEVEL_COLORS.get(level, "white")
        )


_logger = _logging.getLogger(LOGGER_NAME)
_logger.setLevel(_logging.DEBUG)
_logger.propagate = False

_console_handler = _logging.StreamHandler()
_console_handler.setFormatter(
    ColoredFormatter(
        "[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%H:%M:%S"
    )
)

_logger.addHandler(_console_handler)

_file_handler = None
_enabled = True


def _validate_level(level):
    if isinstance(level, str):
        level = level.upper()

        if level not in LEVELS:
            raise ValueError(
                f"Unknown logging level: {level}"
            )

        return LEVELS[level]

    if isinstance(level, int) and not isinstance(level, bool):
        if level in LEVELS.values():
            return level

    raise ValueError("Invalid logging level")


def log(message, level="INFO"):
    if not _enabled:
        return

    numeric_level = _validate_level(level)
    _logger.log(numeric_level, str(message))


def debug(message):
    log(message, "DEBUG")


def info(message):
    log(message, "INFO")


def warning(message):
    log(message, "WARNING")


def error(message):
    log(message, "ERROR")


def critical(message):
    log(message, "CRITICAL")


def set_level(level):
    _logger.setLevel(_validate_level(level))


def set_log_file(path, level=None):
    global _file_handler

    if _file_handler is not None:
        _logger.removeHandler(_file_handler)
        _file_handler.close()
        _file_handler = None

    handler = _logging.FileHandler(
        path,
        encoding="utf-8"
    )

    handler.setFormatter(
        _logging.Formatter(
            "[%(asctime)s] [%(levelname)s] %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
    )

    if level is not None:
        handler.setLevel(_validate_level(level))

    _logger.addHandler(handler)
    _file_handler = handler


def disable_logging():
    global _enabled
    _enabled = False


def enable_logging():
    global _enabled
    _enabled = True