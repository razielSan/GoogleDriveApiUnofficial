import pytest

from google_drive.infrastructure.logging.context import save_headers, Headers
from tests.test_data.safety import SensitiveValue


@pytest.mark.unit
def test_save_headers_valid_headers():
    headers = {
        Headers.CONTENT_TYPE.value: "application/json",
        Headers.REQUEST_ID.value: 1,
        Headers.RETRY_AFTER.value: 3,
    }
    saved = save_headers(headers=headers)
    assert saved == headers


@pytest.mark.unit
def test_save_headers_many_values():
    one = 1
    test = "test"
    tuple_test = (1, 2)

    request_id = 1
    retry_after = 3
    content_type = "application/json"
    headers = {
        Headers.CONTENT_TYPE.value: content_type,
        Headers.REQUEST_ID.value: request_id,
        Headers.RETRY_AFTER.value: retry_after,
        one: one,
        test: test,
        tuple_test: tuple_test,
    }
    saved = save_headers(headers=headers)
    assert saved[Headers.CONTENT_TYPE.value] == content_type
    assert saved[Headers.REQUEST_ID.value] == request_id
    assert saved[Headers.RETRY_AFTER.value] == retry_after
    assert saved.get(one, None) is None
    assert saved.get(test, None) is None
    assert saved.get(tuple_test, None) is None


@pytest.mark.unit
def test_save_headers_one_value():
    content_type = "application/json"
    headers = {
        Headers.CONTENT_TYPE.value: content_type,
    }
    saved = save_headers(headers=headers)
    assert saved[Headers.CONTENT_TYPE.value] == content_type
    assert saved[Headers.REQUEST_ID.value] is None
    assert saved[Headers.RETRY_AFTER.value] is None


@pytest.mark.unit
def test_save_headers_two_values():
    content_type = "application/json"
    request_id = 1
    headers = {
        Headers.CONTENT_TYPE.value: content_type,
        Headers.REQUEST_ID.value: request_id,
    }
    saved = save_headers(headers=headers)
    assert saved[Headers.CONTENT_TYPE.value] == content_type
    assert saved[Headers.REQUEST_ID.value] == request_id
    assert saved[Headers.RETRY_AFTER.value] is None


@pytest.mark.unit
def test_save_headers_empty_headers():
    saved = save_headers(headers={})
    assert saved == {
        Headers.CONTENT_TYPE.value: None,
        Headers.REQUEST_ID.value: None,
        Headers.RETRY_AFTER.value: None,
    }


@pytest.mark.unit
def test_save_headers_unallowed_headers():
    saved = save_headers(headers={"authorization": "Bearer token"})
    assert all(value is None for value in saved.values())


@pytest.mark.unit
@pytest.mark.parametrize(
    "sensitive",
    [
        SensitiveValue.ACCESS_TOKEN.value,
        SensitiveValue.CLIENT_ID.value,
        SensitiveValue.GOOGLE_DRIVE_ID.value,
        SensitiveValue.REFRESH_TOKEN.value,
    ],
)
def test_save_headers_sensitive_values(sensitive) -> None:
    auth = "authorization"
    headers = save_headers({auth: sensitive})

    assert sensitive not in str(headers)
