import logging

import pytest
from pytest_mock import MockFixture

from google_drive.presentation.protocol import ConsoleAdapterProtocol
from google_drive.presentation.exception import AdapterTypeError
from google_drive.infrastructure.logging.dto import adapter_type_error_log_result
from tests.test_data.paths import AdapterTestPath
from tests.test_data.safety import (
    sensitivity_check,
    SensitiveValue,
    sensitivity_check_log,
)


@pytest.mark.unit
def test_confirm_action(mocker: MockFixture, adapter: ConsoleAdapterProtocol) -> None:
    text = "TEST MESSAGE"
    action = True
    confirm_action = mocker.patch(
        AdapterTestPath.CONFIRM.value,
        return_value=True,
    )
    result = adapter.confirm_action(text=text)
    assert result == action
    confirm_action.assert_called_once_with(text)


@pytest.mark.unit
def test_confirm_action_adapter_error(
    mocker: MockFixture,
    adapter: ConsoleAdapterProtocol,
    caplog: pytest.LogCaptureFixture,
) -> None:
    text = "TEST MESSAGE"
    invalid_value = None
    confirm_action = mocker.patch(
        AdapterTestPath.CONFIRM.value, return_value=invalid_value
    )
    with pytest.raises(AdapterTypeError):
        adapter.confirm_action(text=text)

    sensitivity_check(text=caplog.text)
    sensitivity_check_log(
        caplog=caplog,
        log_level=logging.ERROR,
        exc_log_result=adapter_type_error_log_result,
    )

    confirm_action.assert_called_once_with(text)


@pytest.mark.unit
def test_confirm_action_sensetive_input(
    mocker: MockFixture,
    adapter: ConsoleAdapterProtocol,
    caplog: pytest.LogCaptureFixture,
) -> None:
    text = SensitiveValue.REFRESH_TOKEN.value
    invalid_value = None
    mocker.patch(AdapterTestPath.CONFIRM.value, return_value=invalid_value)
    with pytest.raises(AdapterTypeError):
        adapter.confirm_action(text=text)

    sensitivity_check(text=caplog.text)
    sensitivity_check_log(
        caplog=caplog,
        log_level=logging.ERROR,
        exc_log_result=adapter_type_error_log_result,
    )
