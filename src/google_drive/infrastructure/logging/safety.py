from enum import Enum
from typing import List, Optional

import re

from pydantic import ValidationError
from pydantic_core import ErrorDetails


def sanitize_endpoint(url: str) ->  Optional[str]:
    google_url = "https://www.googleapis.com/drive/v3/files"

    if not (
        url.startswith(f"{google_url}?")
        or url.startswith(f"{google_url}/")
    ):
        return None

    _, path = url.split("drive/v3/files")

    path = "drive/v3/files" if path.startswith("?") else "drive/v3/files/{file_id}"
    value = "drive/v3/files(.*)"
    endpoint = re.sub(value, path, url)
    return endpoint


class AllowedErrorFields(str, Enum):
    MESSAGE = "message"
    REASON = "reason"
    LOCATION = "location"
    LOCATION_TYPE = "locationType"


def save_validation_errors(error: ValidationError) -> List[ErrorDetails]:
    errors = error.errors(include_input=False)
    return errors
