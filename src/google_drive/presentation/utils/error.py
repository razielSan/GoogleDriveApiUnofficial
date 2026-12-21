from google_drive.presentation.dto.exception import ExceptionResult
from google_drive.presentation.dispatcher.exception import ALL_EXCEPTION_DISPATCHER

from google_drive.presentation.exception import HandlerErrorNotFoundError


def handle_scenario_error(
    error: Exception,
) -> ExceptionResult:
    for exc, exception_result in ALL_EXCEPTION_DISPATCHER.items():
        if isinstance(error, exc):
            return exception_result
    raise HandlerErrorNotFoundError
