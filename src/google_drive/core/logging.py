import logging
from logging.handlers import RotatingFileHandler

from google_drive.settings.paths import LOG_DIR


class FormatLog:
    QUANTITY: int = 50
    SEPARATOR: str = "-"
    FMT: str = (
        f"{QUANTITY * SEPARATOR}\n[%(asctime)s] "
        "- %(module)s - %(funcName)s:%(lineno)d - [%(levelname)s - %(message)s]"
    )
    DATE_FMT: str = "%Y-%m-%d %H:%M:%S"


def create_logger() -> logging.Logger:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format=FormatLog.FMT,
        filename=LOG_DIR / "application.log",
    )

    formatter = logging.Formatter(fmt=FormatLog.FMT, datefmt=FormatLog.DATE_FMT)
    file_handler = RotatingFileHandler(
        encoding="utf-8",
        filename=LOG_DIR / "application.log",
        backupCount=5,
        maxBytes=5 * 1024 * 1024,
    )
    file_handler.setFormatter(formatter)

    logger = logging.getLogger(__name__)
    logger.addHandler(file_handler)
    return logger
