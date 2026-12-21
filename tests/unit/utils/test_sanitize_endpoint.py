import pytest

from google_drive.infrastructure.logging.safety import sanitize_endpoint
from tests.test_data.safety import SensitiveValue


@pytest.mark.unit
@pytest.mark.parametrize(
    "url, expected_result",
    [
        (
            "https://www.googleapis.com/drive/v3/files?q=name+alt=json",
            "https://www.googleapis.com/drive/v3/files",
        ),
        (
            "https://www.googleapis.com/drive/v3/files/12345?fields=dsd&alt=json",
            "https://www.googleapis.com/drive/v3/files/{file_id}",
        ),
        (
            "https://www.googleapis.com/drive/v3/files/12345",
            "https://www.googleapis.com/drive/v3/files/{file_id}",
        ),
    ],
)
def test_sanitize_endpoint_valid_url(
    url: str,
    expected_result: str,
):
    endpoint = sanitize_endpoint(url)
    assert endpoint == expected_result


@pytest.mark.unit
@pytest.mark.parametrize(
    "url, expected_result",
    [
        (
            "https://www.googleapis.com/drive/v3/files?q=name+%"
            f"refresh_token={SensitiveValue.REFRESH_TOKEN.value}lt=json",
            "https://www.googleapis.com/drive/v3/files",
        ),
        (
            "https://www.googleapis.com/drive/v3/files?q=name+%"
            f"access_token={SensitiveValue.ACCESS_TOKEN.value}lt=json",
            "https://www.googleapis.com/drive/v3/files",
        ),
        (
            "https://www.googleapis.com/drive/v3/files?q=name+%"
            f"client_id={SensitiveValue.CLIENT_ID.value}lt=json",
            "https://www.googleapis.com/drive/v3/files",
        ),
        (
            "https://www.googleapis.com/drive/v3/files"
            f"/{SensitiveValue.GOOGLE_DRIVE_ID.value}?fields=dsd&alt=json",
            "https://www.googleapis.com/drive/v3/files/{file_id}",
        ),
    ],
)
def test_sanitize_endpoint_sensitive_values(
    url: str,
    expected_result: str,
):
    endpoint = sanitize_endpoint(url)
    assert endpoint == expected_result
