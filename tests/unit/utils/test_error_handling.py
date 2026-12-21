from googleapiclient.errors import HttpError
import httplib2
import pytest
import socket
import ssl
from typing import Type

from google_drive.infrastructure.decorators.error_handling import error_handling
from google_drive.domain.exception import (
    GoogleDriveNotFoundError,
    GoogleDrivePermissionError,
    GoogleDriveApiError,
    GoogleDriveConnectionError,
    GoogleDriveError,
)
from google_drive.infrastructure.logging.dto import (
    gd_not_found_error_log_result,
    gd_permission_error_log_result,
    gd_api_error_log_result,
    gd_connection_error_log_result,
)
from google_drive.dto.google_drive import ExceptionLogResult
from tests.test_data.safety import sensitivity_check_log, sensitivity_check


@pytest.mark.unit
def test_error_handling_success() -> None:
    test_data = "test"

    def get_test() -> str:
        return test_data

    decorated = error_handling(get_test)

    assert test_data == decorated()


@pytest.mark.unit
@pytest.mark.parametrize(
    "status_code, expected_exception, error_result",
    [
        (404, GoogleDriveNotFoundError, gd_not_found_error_log_result),
        (403, GoogleDrivePermissionError, gd_permission_error_log_result),
        (400, GoogleDriveApiError, gd_api_error_log_result),
    ],
)
def test_error_handling_http_error(
    caplog: pytest.LogCaptureFixture,
    status_code: int,
    error_result: ExceptionLogResult,
    expected_exception: Type[GoogleDriveError],
) -> None:
    test_id = "12345678910"
    response = httplib2.Response(
        {"status": status_code, "content-type": "application/json"}
    )
    error = HttpError(
        resp=response,
        content=(
            b'{"error": {'
            b'"message": "File not found",'
            b'"errors": [{'
            b'"message": "Test Message",'
            b'"reason": "Test Reason",'
            b'"location": "Test Location",'
            b'"locationType": "Test Location Type"'
            b"}]"
            b"}}"
        ),
        uri=f"https://www.googleapis.com/drive/v3/files/{test_id}",
    )

    def raise_error():
        raise error

    raise_error = error_handling(raise_error)

    with pytest.raises(expected_exception) as exc_info:
        raise_error()


    assert str(status_code) in caplog.text
    assert "Test Reason" in caplog.text
    assert "Test Message" in caplog.text
    assert "Test Location" in caplog.text
    assert "Test Location Type" in caplog.text
    assert "https://www.googleapis.com/drive/v3/files/{file_id}" in caplog.text
    assert test_id not in caplog.text

    assert exc_info.value.__cause__ is error
    sensitivity_check_log(
        caplog=caplog,
        exc_log_result=error_result,
        log_level="ERROR",
    )
    sensitivity_check(text=caplog.text)


@pytest.mark.unit
def test_error_handling_error_details_not_found(
    caplog: pytest.LogCaptureFixture,
) -> None:

    status_code = 404
    response = httplib2.Response(
        {"status": status_code, "content-type": "application/json"}
    )
    error = HttpError(
        resp=response,
        content=(b"test content"),
        uri="https://www.googleapis.com/drive/v3/files/test_id",
    )

    def raise_error():
        raise error

    raise_error = error_handling(raise_error)

    with pytest.raises(GoogleDriveNotFoundError) as exc_info:
        raise_error()

    assert "https://www.googleapis.com/drive/v3/files/{file_id}" in caplog.text
    assert "message: None" in caplog.text
    assert "reason: None" in caplog.text
    assert "location: None" in caplog.text
    assert "location type: None" in caplog.text

    assert exc_info.value.__cause__ is error
    sensitivity_check_log(
        caplog=caplog,
        exc_log_result=gd_not_found_error_log_result,
        log_level="ERROR",
    )
    sensitivity_check(text=caplog.text)


@pytest.mark.unit
@pytest.mark.parametrize(
    "expected_exception",
    [
        ConnectionError,
        socket.timeout,
        ssl.SSLError,
    ],
)
def test_error_handling_connection_error(
    caplog: pytest.LogCaptureFixture,
    expected_exception: Type[BaseException],
) -> None:
    def raise_error():
        raise expected_exception

    raise_error = error_handling(raise_error)

    with pytest.raises(GoogleDriveConnectionError):
        raise_error()

    sensitivity_check_log(
        caplog=caplog,
        exc_log_result=gd_connection_error_log_result,
        log_level="ERROR",
    )
    sensitivity_check(text=caplog.text)
    


@pytest.mark.unit
@pytest.mark.parametrize(
    "expected_exception",
    [
        ValueError,
        ZeroDivisionError,
        TypeError,
    ],
)
def test_error_handling_other_exceptions(
    caplog: pytest.LogCaptureFixture,
    expected_exception: Type[BaseException],
) -> None:
    error = expected_exception("test error")

    def raise_error():
        raise error

    raise_error = error_handling(raise_error)
    with pytest.raises(expected_exception) as exc_info:
        raise_error()

    assert exc_info.value is error
    assert caplog.text == ""
