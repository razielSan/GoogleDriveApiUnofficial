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


@pytest.mark.unit
def test_select_contract(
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
    assert kwargs["cursor_style"] == "cyan"
    assert kwargs["pagination"] is True
    assert callable(kwargs["preprocessor"])

    COLORS = {
        "some text": "yellow",
        FolderActionId.MAIN.value: "red",
        ScenarioId.EXIT.value: "red",
    }

    # Testing the preprocessor contract
    preprocessor = mock_select.call_args.kwargs["preprocessor"]
    for value, color in COLORS.items():
        message = preprocessor(value)
        assert f"[{color}]{value}[/{color}]" == message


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
