from enum import Enum
from typing import Optional, Dict, Mapping

from pydantic import BaseModel

from google_drive.infrastructure.logging.safety import AllowedErrorFields


class HttpErrorContext(BaseModel):
    operation: str
    status_code: Optional[int] = None
    endpoint: Optional[str] = None
    message: Optional[str] = None
    reason: Optional[str] = None
    location: Optional[str] = None
    locationType: Optional[str] = None


class Headers(str, Enum):
    CONTENT_TYPE = "content-type"
    RETRY_AFTER = "retry-after"
    REQUEST_ID = "request-id"


def save_headers(headers: Mapping[str, str]) -> Dict[str, Optional[str]]:
    return {
        Headers.CONTENT_TYPE.value: headers.get(
            Headers.CONTENT_TYPE.value,
            None,
        ),
        Headers.RETRY_AFTER.value: headers.get(
            Headers.RETRY_AFTER.value,
            None,
        ),
        Headers.REQUEST_ID.value: headers.get(
            Headers.REQUEST_ID.value,
            None,
        ),
    }


def save_context(
    status_code: object,
    operation: str,
    error_details: object,
    endpoint: Optional[str],
) -> HttpErrorContext:
    if not isinstance(status_code, int) or isinstance(status_code, bool):
        status_code = None
    if (
        isinstance(error_details, list)
        and error_details
        and len(error_details) == 1
        and isinstance(error_details[0], dict)
    ):
        return HttpErrorContext(
            endpoint=endpoint,
            status_code=status_code,
            operation=operation,
            message=error_details[0].get(AllowedErrorFields.MESSAGE.value, None),
            reason=error_details[0].get(AllowedErrorFields.REASON.value, None),
            location=error_details[0].get(AllowedErrorFields.LOCATION.value, None),
            locationType=error_details[0].get(
                AllowedErrorFields.LOCATION_TYPE.value, None
            ),
        )
    return HttpErrorContext(
        endpoint=endpoint,
        status_code=status_code,
        operation=operation,
    )
