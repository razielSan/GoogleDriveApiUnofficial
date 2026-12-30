import logging

from google_drive.dto.google_drive import ExceptionLogResult
from google_drive.domain.exception import GoogleDriveErrorCode
from google_drive.presentation.exception import PresentationErrorCode


gd_connection_error_log_result = ExceptionLogResult(
    code=GoogleDriveErrorCode.GD_001.value,
    message="Google Drive connection error",
)
gd_api_error_log_result = ExceptionLogResult(
    code=GoogleDriveErrorCode.GD_002.value,
    message="Google Drive API request failed",
)
gd_not_found_error_log_result = ExceptionLogResult(
    code=GoogleDriveErrorCode.GD_003.value,
    message="Google Drive object not found",
)
gd_permission_error_log_result = ExceptionLogResult(
    code=GoogleDriveErrorCode.GD_004.value,
    message="Google Drive access denied or quota exceeded",
)

gd_file_not_writable_error_log_result = ExceptionLogResult(
    code=GoogleDriveErrorCode.GD_005.value,
    message='This Google Drive file cannot be modified',
    reason="fileNeverWritable",
    log_level=logging.INFO
)

gd_object_not_found_error_log_result = ExceptionLogResult(
    code=GoogleDriveErrorCode.GD_006.value,
    message='The requested object was not found',
    reason="notFound",
    log_level=logging.INFO
)

handler_not_found_error_log_result = ExceptionLogResult(
    code=PresentationErrorCode.P_001.value,
    message="Handler was not found",
)

scenario_not_found_error_log_result = ExceptionLogResult(
    code=PresentationErrorCode.P_002.value,
    message="Scenario was not found",
)

choices_empty_error_log_result = ExceptionLogResult(
    code=PresentationErrorCode.P_003.value,
    message="Choices cannot be empty",
)

choices_type_error_log_result = ExceptionLogResult(
    code=PresentationErrorCode.P_004.value,
    message="Choices must be a sequence of strings",
)

adapter_type_error_log_result = ExceptionLogResult(
    code=PresentationErrorCode.P_005.value,
    message="An unexpected data type was received",
)

pydantic_validation_error_log_result = ExceptionLogResult(
    code=PresentationErrorCode.P_006.value,
    message="Google Drive response validation failed",
)

handler_error_not_found_log_result = ExceptionLogResult(
    code=PresentationErrorCode.P_007.value,
    message="Error handler not found",
    log_level=logging.WARNING
)


