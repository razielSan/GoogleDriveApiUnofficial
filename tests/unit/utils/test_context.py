import pytest

from google_drive.infrastructure.logging.context import save_context, HttpErrorContext


@pytest.mark.unit
def test_save_context_valid_context() -> None:
    status_code = 400
    endpoint = "test endpoint"
    operation = "function"
    detail = "test"
    error_details = {}
    for error in HttpErrorContext.model_fields.keys():
        error_details[error] = detail

    context = save_context(
        status_code=status_code,
        operation=operation,
        endpoint=endpoint,
        error_details=[error_details],
    )

    assert context.status_code == status_code
    assert context.endpoint == endpoint
    assert context.operation == operation
    assert context.message == detail
    assert context.location == detail
    assert context.locationType == detail
    assert context.reason == detail


@pytest.mark.unit
@pytest.mark.parametrize(
    "error_details",
    [
        "test error details",
        [],
        [["test data"]],
        [{1: 2}, {3: 4}]
    ]
)
def test_save_context_invalide_context(error_details) -> None:
    status_code = 400
    endpoint = "test endpoint"
    operation = "function"
    context = save_context(
        status_code=status_code,
        operation=operation,
        endpoint=endpoint,
        error_details=error_details,
    )

    assert context.status_code == status_code
    assert context.endpoint == endpoint
    assert context.operation == operation
    assert context.message is None
    assert context.location is None
    assert context.locationType is None
    assert context.reason is None

@pytest.mark.unit
@pytest.mark.parametrize(
    "status_code",
    [
        "str",
        1.5,
        [1, 2, 3],
        {1: 2},
        True,
        (1, 2, 3),
        {1, 2, 3},
        b"12345",
        None,
    ]
)
def test_save_context_any_status_code(status_code) -> None:
    endpoint = "test endpoint"
    operation = "function"

    detail  = "test"
    error_details = {}
    for error in HttpErrorContext.model_fields.keys():
        error_details[error] = detail

    context = save_context(
        status_code=status_code,
        operation=operation,
        endpoint=endpoint,
        error_details=[error_details],
    )

    assert context.status_code is None
    assert context.endpoint == endpoint
    assert context.operation == operation
    assert context.message == detail
    assert context.location == detail
    assert context.locationType == detail
    assert context.reason == detail