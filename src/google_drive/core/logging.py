import logging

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
        filename=LOG_DIR / "application.log",
        level=logging.INFO,
        format=FormatLog.FMT,
        datefmt=FormatLog.DATE_FMT,
    )
    logger = logging.getLogger(__name__)

    return logger
