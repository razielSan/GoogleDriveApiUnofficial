import pytest
from pytest_mock import MockerFixture


from google_drive.application.domain.protocol import ConsoleAdapterProtocol
from google_drive.test_data.paths import AdapterTestPath
from google_drive.presentation.exception import (
    AdapterTypeError,
)


@pytest.mark.unit
def test_enter_text_success(
    adapter: ConsoleAdapterProtocol, mocker: MockerFixture
) -> None:
    message = "Hello World"
    color = "blue"
    prompt = mocker.patch(AdapterTestPath.PROMPT.value, return_value=message)
    returned_text = adapter.enter_text(message=message, color=color)
    assert returned_text == message
    prompt.assert_called_once_with(prompt=f"[{color}]{message}[/{color}]")


@pytest.mark.unit
def test_enter_text_re_entry(
    adapter: ConsoleAdapterProtocol, mocker: MockerFixture
) -> None:
    message = "Hello World"
    incorrected_result = ""
    color = "blue"
    prompt = mocker.patch(
        AdapterTestPath.PROMPT.value, side_effect=[incorrected_result, message]
    )
    returned_text = adapter.enter_text(message=message, color=color)
    assert returned_text == message

    assert prompt.call_count == 2
    prompt.assert_any_call(prompt=f"[{color}]{message}[/{color}]")


@pytest.mark.unit
def test_enter_text_adapter_error(
    mocker: MockerFixture,
    adapter: ConsoleAdapterProtocol,
) -> None:
    message = "Hello World"
    color = "blue"
    prompt = mocker.patch(AdapterTestPath.PROMPT.value, return_value=None)
    with pytest.raises(AdapterTypeError):
        adapter.enter_text(message="Hello World", color=color)
    prompt.assert_called_once_with(prompt=f"[{color}]{message}[/{color}]")
