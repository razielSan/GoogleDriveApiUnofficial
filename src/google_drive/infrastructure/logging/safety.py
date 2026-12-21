from enum import Enum
from typing import List, Optional
import re

from pydantic import ValidationError
from pydantic_core import ErrorDetails

from google_drive.application.api.settings import api_settings


def sanitize_endpoint(url: str) ->  Optional[str]:
    if not (
        url.startswith(f"{api_settings.url}?")
        or url.startswith(f"{api_settings.url}/")
    ):
        return None

    _, path = url.split(api_settings.files_path)

    path = api_settings.files_path if path.startswith("?") else api_settings.safe_files_path
    value = f"{api_settings.files_path}(.*)"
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
