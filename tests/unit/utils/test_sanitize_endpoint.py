import pytest

from google_drive.infrastructure.logging.safety import sanitize_endpoint
from google_drive.application.api.settings import api_settings
from tests.test_data.safety import SensitiveValue


@pytest.mark.unit
@pytest.mark.parametrize(
    "url, expected_result",
    [
        (
            f"{api_settings.url}?q=name+alt=json",
            api_settings.url
        ),
        (
            f"{api_settings.url}/12345?fields=dsd&alt=json",
            api_settings.safe_url,
        ),
        (
            f"{api_settings.url}/12345",
            api_settings.safe_url,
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
            f"{api_settings.url}?q=name+%"
            f"refresh_token={SensitiveValue.REFRESH_TOKEN.value}lt=json",
            api_settings.url,
        ),
        (
            f"{api_settings.url}?q=name+%"
            f"access_token={SensitiveValue.ACCESS_TOKEN.value}lt=json",
            api_settings.url,
        ),
        (
            f"{api_settings.url}?q=name+%"
            f"client_id={SensitiveValue.CLIENT_ID.value}lt=json",
            api_settings.url,
        ),
        (
            f"{api_settings.url}"
            f"/{SensitiveValue.GOOGLE_DRIVE_ID.value}?fields=dsd&alt=json",
            api_settings.safe_url,
        ),
    ],
)
def test_sanitize_endpoint_sensitive_values(
    url: str,
    expected_result: str,
):
    endpoint = sanitize_endpoint(url)
    assert endpoint == expected_result
