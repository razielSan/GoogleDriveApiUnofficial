from unittest.mock import Mock

import pytest

from google_drive.test_data.service import FakeGoogleDriveService
from google_drive.application.domain.protocol import ConsoleAdapterProtocol
from google_drive.presentation.event import FolderActionId
from google_drive.dto.google_drive import Folder
from google_drive.presentation.handler.ger_folder_name import get_folder_name
from google_drive.dto.google_drive import ActionResult
from google_drive.presentation.settings import find_folder_scenario


@pytest.mark.integration
def test_get_folder_name_success():
    folder = Folder(
        id="1",
        name="Emulator",
        parents=["0"],
        parent_name="Мой диск",
    )
    service = FakeGoogleDriveService(
        folders=[
            folder,
            Folder(
                id="2",
                name="Nes",
                parents=["1"],
                parent_name="Emulator",
            ),
            Folder(
                id="2",
                name="Sega",
                parents=["1"],
                parent_name="Emulator",
            ),
        ]
    )

    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    console_adapter.enter_text.return_value = folder.name
    console_adapter.select.return_value = f"1. {folder.parent_name}/{folder.name}"
    action_folder = get_folder_name(
        service=service,
        console_adapter=console_adapter,
    )
    result_test = ActionResult(
        next_action=FolderActionId.ACTION_FOLDER.value,
        folder=folder,
    )
    assert action_folder == result_test


@pytest.mark.integration
def test_not_found_then_found():
    folder = Folder(
        id="1",
        name="Emulator",
        parents=["0"],
        parent_name="Мой диск",
    )
    service = FakeGoogleDriveService(
        folders=[
            folder,
            Folder(
                id="2",
                name="Nes",
                parents=["1"],
                parent_name="Emulator",
            ),
            Folder(
                id="2",
                name="Sega",
                parents=["1"],
                parent_name="Emulator",
            ),
        ]
    )
    not_found_folder_name = "Test"

    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    console_adapter.enter_text.side_effect = [
        not_found_folder_name,
        folder.name,
    ]

    console_adapter.select.return_value = f"1. {folder.parent_name}/{folder.name}"
    action_folder = get_folder_name(
        service=service,
        console_adapter=console_adapter,
    )
    result_test = ActionResult(
        next_action=FolderActionId.ACTION_FOLDER.value,
        folder=folder,
    )

    console_adapter.console_print.assert_any_call(
        message=find_folder_scenario.NOT_FOUND_FOLDER_MESSAGE.format(
            name=not_found_folder_name,
        ),
        color="red",
    )
    assert console_adapter.enter_text.call_count == 2
    assert action_folder == result_test



@pytest.mark.integration
def test_not_found_folder_and_exit():
    folder = Folder(
        id="1",
        name="Emulator",
        parents=["0"],
        parent_name="Мой диск",
    )
    service = FakeGoogleDriveService(
        folders=[
            folder,
        ]
    )

    text = ["Test", "Test2", "Test3"]
    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    console_adapter.enter_text.side_effect = [
        *text,
        KeyboardInterrupt("Exit"),
    ]
    with pytest.raises(KeyboardInterrupt):
        get_folder_name(
            service=service,
            console_adapter=console_adapter,
        )
    assert console_adapter.enter_text.call_count == len(text) + 1
    for name in text:
        console_adapter.console_print.assert_any_call(
            message=find_folder_scenario.NOT_FOUND_FOLDER_MESSAGE.format(
                name=name,
            ),
            color="red",
        )
