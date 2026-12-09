from unittest.mock import Mock

import pytest

from google_drive.presentation.handler.action import rename_folder
from google_drive.test_data.service import FakeGoogleDriveService
from google_drive.application.domain.protocol import ConsoleAdapterProtocol
from google_drive.dto.google_drive import Folder
from google_drive.presentation.settings import FolderActionId
from google_drive.dto.google_drive import ActionResult


@pytest.mark.integration
def test_rename_folder_succes():

    current_folder = Folder(
        id="1",
        name="current folder",
        parents=["0"],
        parent_name="My disk",
    )

    changed_folder = Folder(
        id=current_folder.id,
        name="test",
        parents=current_folder.parents,
        parent_name=current_folder.parent_name,
    )

    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    service = FakeGoogleDriveService(
        folders=[current_folder],
    )

    console_adapter.enter_text.return_value = changed_folder.name
    console_adapter.confirm_action.return_value = True

    action_result = rename_folder(
        folder=current_folder,
        service=service,
        console_adapter=console_adapter,
    )

    exit_result = ActionResult(
        next_action=FolderActionId.ACTION_FOLDER.value, folder=changed_folder
    )

    assert action_result == exit_result

    folders = service.processing_get_full_information_folders(name=changed_folder.name)
    assert folders == [changed_folder]
    assert (
        len(service.processing_get_full_information_folders(name=current_folder.name))
        == 0
    )
    assert console_adapter.enter_text.call_count >= 1
    assert console_adapter.confirm_action.call_count >= 1


@pytest.mark.integration
def test_rename_folder_and_cancel():

    current_folder = Folder(
        id="1",
        name="current folder",
        parents=["0"],
        parent_name="My disk",
    )

    changed_folder = Folder(
        id=current_folder.id,
        name="test",
        parents=current_folder.parents,
        parent_name=current_folder.parent_name,
    )

    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    service = FakeGoogleDriveService(
        folders=[current_folder],
    )

    console_adapter.enter_text.return_value = changed_folder.name
    console_adapter.confirm_action.return_value = False

    action_result = rename_folder(
        folder=current_folder,
        service=service,
        console_adapter=console_adapter,
    )

    exit_result = ActionResult(
        next_action=FolderActionId.ACTION_FOLDER.value, folder=current_folder
    )

    assert action_result == exit_result

    folders = service.processing_get_full_information_folders(name=current_folder.name)
    assert folders == [current_folder]
    assert (
        len(service.processing_get_full_information_folders(name=changed_folder.name))
        == 0
    )

    assert console_adapter.enter_text.call_count >= 1
    assert console_adapter.confirm_action.call_count >= 1
