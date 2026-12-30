from dataclasses import dataclass


@dataclass(frozen=True)
class ExceptionResult:
    message: str
    color: str = "red"
    escape: bool = False


gd_connection_error = ExceptionResult(
    message="There was a crash when trying to connect to Google."
    " Try to make a request again",
)

gd_permission_error = ExceptionResult(
    message="Google Drive access denied or quota exceeded. Repeat the request later",
    escape=True,
)

gd_not_found_error = ExceptionResult(
    message="Google Drive object not found. "
    "Make sure that you have configured the Google Drive API",
    escape=True,
)

gd_api_error = ExceptionResult(
    message="Google Drive API request failed. Try again later",
)

scenario_not_found_error = ExceptionResult(
    message="The requested action is unavailable. Please restart the application.",
)

choices_empty_error = ExceptionResult(
    message="No available options were found. Please restart the application.",
)

choices_type_error = ExceptionResult(
    message="Unable to display the available options. Please restart the application.",
)

handler_not_found_error = ExceptionResult(
    message="The requested operation could not be performed. Please try again",
)

handler_error_not_found = ExceptionResult(
    message="Internal application error. Please try again",
)

adapter_type_error = ExceptionResult(
    message="An error occurred while processing your input. Please try again.",
)

pydantic_validation_error = ExceptionResult(
    message="Google Drive returned an unexpected response. Please try again later.",   
)


gd_file_not_writable_error = ExceptionResult(
    message="This object is protected from changes"
)

gd_object_not_found_error = ExceptionResult(
    message="Object not found. Check the ID and try again.",
    escape=False,
)