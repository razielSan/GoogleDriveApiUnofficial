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
    GoogleDriveFileNotWritableError,
    GoogleDriveObjectNotFoundError
)
from google_drive.infrastructure.logging.dto import (
    gd_api_error_log_result,
    gd_connection_error_log_result,
    gd_not_found_error_log_result,
    gd_permission_error_log_result,
    gd_file_not_writable_error_log_result,
    gd_object_not_found_error_log_result,
)
from google_drive.infrastructure.logging.format import (
    structure_log,
    write_a_message_to_the_log,
)
from google_drive.infrastructure.logging.context import save_context, save_headers
from google_drive.infrastructure.logging.safety import sanitize_endpoint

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
            error_details = err.error_details
            saved_context = save_context(
                status_code=err.status_code,
                operation=func.__name__,
                endpoint=sanitize_endpoint(url=err.uri),
                error_details=error_details,
            )
            saved_headers = save_headers(headers=err.resp)
            context_message = structure_log(
                context=saved_context, headers=saved_headers
            )

            if err.status_code == 404:
                if saved_context.reason == gd_object_not_found_error_log_result.reason:
                    write_a_message_to_the_log(
                        logger=logger,
                        exception=gd_object_not_found_error_log_result,
                        context=context_message,
                    )
                    raise GoogleDriveObjectNotFoundError from err
                write_a_message_to_the_log(
                    logger=logger,
                    exception=gd_not_found_error_log_result,
                    context=context_message,
                )
                raise GoogleDriveNotFoundError from err

            if err.status_code == 403:
                if saved_context.reason == gd_file_not_writable_error_log_result.reason:
                    write_a_message_to_the_log(
                        logger=logger,
                        exception=gd_file_not_writable_error_log_result,
                        context=context_message,
                    )
                    raise GoogleDriveFileNotWritableError from err
                write_a_message_to_the_log(
                    logger=logger,
                    exception=gd_permission_error_log_result,
                    context=context_message,
                )
                raise GoogleDrivePermissionError from err
            write_a_message_to_the_log(
                logger=logger,
                exception=gd_api_error_log_result,
                context=context_message,
            )
            raise GoogleDriveApiError from err

        except (ssl.SSLError, socket.timeout, ConnectionError) as err:
            write_a_message_to_the_log(
                logger=logger,
                exception=gd_connection_error_log_result,
            )
            raise GoogleDriveConnectionError from err

    return wrapper
