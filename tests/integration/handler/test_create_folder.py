from unittest.mock import Mock

import pytest

from google_drive.presentation.handler.action import create_folder
from google_drive.test_data.service import FakeGoogleDriveService
from google_drive.application.domain.protocol import ConsoleAdapterProtocol
from google_drive.dto.google_drive import Folder
from google_drive.presentation.settings import FolderActionId
from google_drive.presentation.settings import create_folder_scenario
from google_drive.dto.google_drive import ActionResult


@pytest.mark.integration
def test_create_folder_and_navigate_to_it():

    current_folder = Folder(
        id="1",
        name="current folder",
        parents=["0"],
        parent_name="My disk",
    )

    created_folder = Folder(
        id="2",
        name="test",
        parents=[current_folder.id],
        parent_name=current_folder.name,
    )

    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    service = FakeGoogleDriveService()

    console_adapter.enter_text.return_value = created_folder.name
    console_adapter.confirm_action.side_effect = [True, True]

    action_result = create_folder(
        folder=current_folder,
        service=service,
        console_adapter=console_adapter,
    )
    exit_result = ActionResult(
        next_action=FolderActionId.ACTION_FOLDER.value, folder=created_folder
    )

    assert action_result == exit_result
    assert console_adapter.confirm_action.call_count == 2
    assert console_adapter.enter_text.call_count == 1


@pytest.mark.integration
def test_create_folder_and_return_to_current_folder():
    current_folder = Folder(
        id="1", name="current folder", parents=["0"], parent_name="My disk"
    )

    created_folder = Folder(
        id="2",
        name="test",
        parents=[current_folder.id],
        parent_name=current_folder.name,
    )

    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    service = FakeGoogleDriveService()

    console_adapter.enter_text.return_value = created_folder.name
    console_adapter.confirm_action.side_effect = [True, False]

    action_result = create_folder(
        folder=current_folder,
        service=service,
        console_adapter=console_adapter,
    )
    exit_result = ActionResult(
        next_action=FolderActionId.ACTION_FOLDER.value, folder=current_folder
    )

    assert console_adapter.confirm_action.call_count == 2
    assert action_result == exit_result


@pytest.mark.integration
def test_cancel_creation_folder():

    current_folder = Folder(id="1", name="Test", parents=["0"], parent_name="My disk")
    created_folder_name = "data"
    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    service = FakeGoogleDriveService()

    console_adapter.enter_text.return_value = created_folder_name
    console_adapter.confirm_action.return_value = False

    action_result = create_folder(
        folder=current_folder,
        service=service,
        console_adapter=console_adapter,
    )

    console_adapter.console_print.assert_any_call(
        message=create_folder_scenario.CANCEL,
        color=create_folder_scenario.COLOR,
    )
    exit_result = ActionResult(
        next_action=FolderActionId.ACTION_FOLDER.value, folder=current_folder
    )
    assert console_adapter.confirm_action.call_count == 1
    assert action_result == exit_result
