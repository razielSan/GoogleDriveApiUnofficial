import pytest
from pytest_mock import MockFixture

from google_drive.application.domain.protocol import ConsoleAdapterProtocol
from google_drive.test_data.paths import AdapterTestPath
from google_drive.presentation.exception import AdapterTypeError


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
) -> None:
    text = "TEST MESSAGE"
    incorrected_value = None
    confirm_action = mocker.patch(
        AdapterTestPath.CONFIRM.value,
        return_value=incorrected_value
    )
    with pytest.raises(AdapterTypeError):
        adapter.confirm_action(text=text)
    
    confirm_action.assert_called_once_with(text)