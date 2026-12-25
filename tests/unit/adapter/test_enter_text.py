import pytest
from pytest_mock import MockerFixture
import logging


from google_drive.presentation.protocol import ConsoleAdapterProtocol
from google_drive.presentation.exception import (
    AdapterTypeError,
)
from tests.test_data.paths import AdapterTestPath
from tests.test_data.safety import sensitivity_check, SensitiveValue, sensitivity_check_log
from google_drive.infrastructure.logging.dto import adapter_type_error_log_result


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
    invalid_result = ""
    color = "blue"
    prompt = mocker.patch(
        AdapterTestPath.PROMPT.value, side_effect=[invalid_result, message]
    )
    returned_text = adapter.enter_text(message=message, color=color)
    assert returned_text == message

    assert prompt.call_count == 2
    prompt.assert_any_call(prompt=f"[{color}]{message}[/{color}]")


@pytest.mark.unit
def test_enter_text_adapter_error(
    mocker: MockerFixture,
    adapter: ConsoleAdapterProtocol,
    caplog: pytest.LogCaptureFixture
) -> None:
    message = "Hello World"
    color = "blue"
    prompt = mocker.patch(AdapterTestPath.PROMPT.value, return_value=None)

    with pytest.raises(AdapterTypeError):
        adapter.enter_text(message=message, color=color)

    sensitivity_check(text=caplog.text)
    sensitivity_check_log(
        caplog=caplog,
        log_level=logging.ERROR,
        exc_log_result=adapter_type_error_log_result
    )
    prompt.assert_called_once_with(prompt=f"[{color}]{message}[/{color}]")


@pytest.mark.unit
def test_enter_text_adapter_sensitive_input(
    mocker: MockerFixture,
    adapter: ConsoleAdapterProtocol,
    caplog: pytest.LogCaptureFixture,
) -> None:
    message = SensitiveValue.ACCESS_TOKEN.value
    color = "blue"
    mocker.patch(
        AdapterTestPath.PROMPT.value, return_value=SensitiveValue.ACCESS_TOKEN.value
    )
    text = adapter.enter_text(message=message, color=color)

    assert text == message

    sensitivity_check(text=caplog.text)



@pytest.mark.unit
def test_enter_text_adapter_sensitive_input_error(
    mocker: MockerFixture,
    adapter: ConsoleAdapterProtocol,
    caplog: pytest.LogCaptureFixture,
) -> None:
    message = SensitiveValue.ACCESS_TOKEN.value
    color = "blue"
    mocker.patch(AdapterTestPath.PROMPT.value, return_value=None)
    with pytest.raises(AdapterTypeError):
        adapter.enter_text(message=message, color=color)

    sensitivity_check(text=caplog.text)
    sensitivity_check_log(
        caplog=caplog,exc_log_result=adapter_type_error_log_result, log_level=logging.ERROR
    )

