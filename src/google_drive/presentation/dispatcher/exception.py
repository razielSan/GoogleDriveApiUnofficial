from typing import Union, Type, Mapping

from google_drive.domain.exception import (
    GoogleDriveError,
    GoogleDriveApiError,
    GoogleDriveConnectionError,
    GoogleDriveNotFoundError,
    GoogleDrivePermissionError,
    GoogleDriveFileNotWritableError,
    GoogleDriveObjectNotFoundError,
)
from google_drive.presentation.exception import (
    GoogleDrivePresentaionError,
    ChoicesEmptyError,
    ChoicesTypeError,
    ScenarioNotFoundError,
    AdapterTypeError,
    PydanticValidationError
)
from google_drive.presentation.dto.exception import (
    gd_api_error,
    gd_connection_error,
    gd_not_found_error,
    gd_permission_error,
    scenario_not_found_error,
    choices_empty_error,
    choices_type_error,
    adapter_type_error,
    pydantic_validation_error,
    gd_file_not_writable_error,
    gd_object_not_found_error,
)
from google_drive.presentation.dto.exception import ExceptionResult


ExceptionType = Union[
    Type[GoogleDriveError],
    Type[GoogleDrivePresentaionError],
]

API_EXCEPTION_DISPATCHER: Mapping[ExceptionType, ExceptionResult] = {
    GoogleDriveConnectionError: gd_connection_error,
    GoogleDrivePermissionError: gd_permission_error,
    GoogleDriveNotFoundError: gd_not_found_error,
    GoogleDriveApiError: gd_api_error,
    GoogleDriveFileNotWritableError: gd_file_not_writable_error,
    GoogleDriveObjectNotFoundError: gd_object_not_found_error
}

PRESENTATION_EXCEPTION_DISPATCHER: Mapping[ExceptionType, ExceptionResult] = {
    ScenarioNotFoundError: scenario_not_found_error,
    ChoicesEmptyError: choices_empty_error,
    ChoicesTypeError: choices_type_error,
    AdapterTypeError: adapter_type_error,
    PydanticValidationError: pydantic_validation_error
}


ALL_EXCEPTION_DISPATCHER: Mapping[ExceptionType, ExceptionResult] = {
    **API_EXCEPTION_DISPATCHER,
    **PRESENTATION_EXCEPTION_DISPATCHER,
}
