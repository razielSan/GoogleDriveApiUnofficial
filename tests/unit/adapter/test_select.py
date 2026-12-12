from unittest.mock import Mock
from typing import Union, List, Type

import pytest

from google_drive.application.domain.protocol import ConsoleAdapterProtocol
from google_drive.test_data.paths import AdapterTestPath
from google_drive.presentation.settings import ScenarioId
from google_drive.presentation.event import FolderActionId
from google_drive.presentation.exception import (
    ChoicesEmptyError,
    ChoicesTypeError,
    AdapterTypeError,
    GoogleDrivePresentaionError,
)
from google_drive.presentation.user.settings import adapter_settings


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
    "error, incorrect_choices",
    [
        (ChoicesTypeError, "some text"),
        (
            ChoicesEmptyError,
            [],
        ),
        (ChoicesTypeError, ["some text", ["some text"]]),
    ],
)
def test_select_errors(
    adapter: ConsoleAdapterProtocol,
    error: Type[GoogleDrivePresentaionError],
    incorrect_choices: Union[str, List[str]],
) -> None:
    with pytest.raises(error):
        adapter.select(choices=incorrect_choices)


@pytest.mark.unit
def test_select_adapter_type_error(
    adapter: ConsoleAdapterProtocol,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    incorrect_choices = None
    mock_select = Mock(return_value=incorrect_choices)
    monkeypatch.setattr(AdapterTestPath.ADAPTER_SELECT, mock_select)

    with pytest.raises(AdapterTypeError):
        adapter.select(choices=["first"])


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
