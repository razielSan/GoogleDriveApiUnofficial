from typing import Callable, TypeVar
from typing_extensions import ParamSpec
from functools import wraps
import logging
import socket
import ssl

from googleapiclient.errors import HttpError

from google_drive.domain.exception import (
    GoogleDriveApiError,
    GoogleDriveNotFoundError,
    GoogleDrivePermissionError,
    GoogleDriveConnectionError,
)

P = ParamSpec("P")
R = TypeVar("R")


logger = logging.getLogger(__name__)


def error_handling(func: Callable[P, R]) -> Callable[P, R]:
    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        try:

            result = func(*args, **kwargs)
            return result
        except HttpError as err:
            status = err.resp.status

            if status == 404:
                logger.info(
                    "Google Drive object not found. HTTP status: %s",
                    status,
                )
                raise GoogleDriveNotFoundError from err

            if status == 403:
                logger.warning(
                    "Google Drive access denied or quota exceeded. HTTP status: %s",
                    status,
                )
                raise GoogleDrivePermissionError from err

            logger.exception("Google Drive API request failed. HTTP status: %s", status)
            raise GoogleDriveApiError from err

        except (ssl.SSLError, socket.timeout, ConnectionError) as err:
            logger.exception("Google Drive connection error")

            raise GoogleDriveConnectionError from err

    return wrapper
