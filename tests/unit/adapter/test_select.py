from unittest.mock import Mock
from typing import Union, List, Type
import logging

import pytest

from google_drive.presentation.protocol import ConsoleAdapterProtocol
from tests.test_data.paths import AdapterTestPath
from google_drive.presentation.settings import ScenarioId
from google_drive.presentation.event import FolderActionId
from google_drive.presentation.exception import (
    ChoicesEmptyError,
    ChoicesTypeError,
    AdapterTypeError,
    GoogleDrivePresentaionError,
)
from google_drive.presentation.user.settings import adapter_settings
from google_drive.infrastructure.logging.dto import (
    choices_empty_error_log_result,
    choices_type_error_log_result,
    adapter_type_error_log_result
)
from tests.test_data.safety import sensitivity_check,sensitivity_check_log
from google_drive.dto.google_drive import ExceptionLogResult

@pytest.mark.unit
def test_select_success(
    adapter: ConsoleAdapterProtocol,
    monkeypatch: pytest.MonkeyPatch,
) -> None:

    choiced = "Second"
    choices = ["First", choiced, "Third"]
    pointer = "->"

    mock_select = Mock(return_value=choiced)
    monkeypatch.setattr(AdapterTestPath.ADAPTER_SELECT, mock_select)
    selected = adapter.select(choices=choices, pointer=pointer)

    assert selected == choiced

    kwargs = mock_select.call_args.kwargs

    assert kwargs["options"] == choices
    assert kwargs["cursor"] == pointer
    assert kwargs["pagination"] is True
    assert callable(kwargs["preprocessor"])


@pytest.mark.unit
@pytest.mark.parametrize(
    "error, incorrect_choices, result_error",
    [
        (ChoicesTypeError, "some text", choices_type_error_log_result),
        (
            ChoicesEmptyError,
            [],
            choices_empty_error_log_result
        ),
        (ChoicesTypeError, ["some text", ["some text"]], choices_type_error_log_result)
    ],
)
def test_select_errors(
    adapter: ConsoleAdapterProtocol,
    error: Type[GoogleDrivePresentaionError],
    incorrect_choices: Union[str, List[str]],
    caplog: pytest.LogCaptureFixture,
    result_error: ExceptionLogResult,
) -> None:
    with pytest.raises(error):
        adapter.select(choices=incorrect_choices)
    
    sensitivity_check(text=caplog.text)
    sensitivity_check_log(
        caplog=caplog,
        exc_log_result=result_error,
        log_level=logging.ERROR
    )



@pytest.mark.unit
def test_select_adapter_type_error(
    adapter: ConsoleAdapterProtocol,
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    incorrect_choices = None
    mock_select = Mock(return_value=incorrect_choices)
    monkeypatch.setattr(AdapterTestPath.ADAPTER_SELECT, mock_select)

    with pytest.raises(AdapterTypeError):
        adapter.select(choices=["first"])

    sensitivity_check(text=caplog.text)
    sensitivity_check_log(
        caplog=caplog,
        exc_log_result=adapter_type_error_log_result,
        log_level=logging.ERROR,
    )


@pytest.mark.unit
def test_select_preprocessor_adapter(
    adapter: ConsoleAdapterProtocol,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    choiced = "Thirds"
    choices = ["First", "Second", choiced]
    pointer = "->"

    mock_select = Mock(return_value=choiced)
    monkeypatch.setattr(AdapterTestPath.ADAPTER_SELECT, mock_select)
    adapter.select(choices=choices, pointer=pointer)

    preprocessor = mock_select.call_args.kwargs["preprocessor"]

    some_text = "Find Folder"
    assert (
        preprocessor(some_text)
        == f"[{adapter_settings.select_choiced_color}]{some_text}[/{adapter_settings.select_choiced_color}]"
    )
    assert (
        preprocessor(ScenarioId.EXIT.value)
        == f"[{adapter_settings.select_exit_color}]{ScenarioId.EXIT.value}[/{adapter_settings.select_exit_color}]"
    )
    assert (
        preprocessor(FolderActionId.MAIN.value)
        == f"[{adapter_settings.select_exit_color}]{FolderActionId.MAIN.value}[/{adapter_settings.select_exit_color}]"
    )
