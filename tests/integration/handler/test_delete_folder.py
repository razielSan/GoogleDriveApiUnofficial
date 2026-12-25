from pytest_mock import MockFixture

import pytest

from google_drive.presentation.handler.action import delete_folder
from google_drive.presentation.protocol import ConsoleAdapterProtocol
from tests.test_data.service import FakeGoogleDriveService
from google_drive.dto.google_drive import Folder, ActionResult
from google_drive.presentation.event import FolderActionId
from google_drive.presentation.settings import delete_folder_scenario


@pytest.mark.integration
def test_delete_folder_first_exit(
    adapter: ConsoleAdapterProtocol,
    mocker: MockFixture,
):
    folder = Folder(id="1", name="Test", parent_name="parent", parents=["0"])
    confirm_action = mocker.patch.object(adapter, "confirm_action")
    confirm_action.return_value = False

    action_result = delete_folder(
        folder=folder,
        service=FakeGoogleDriveService(),
        console_adapter=adapter,
    )

    assert action_result == ActionResult(
        folder=folder,
        next_action=FolderActionId.ACTION_FOLDER.value,
    )
    confirm_action.assert_called_once_with(text=delete_folder_scenario.MESSAGE)
    assert confirm_action.call_count == 1


@pytest.mark.integration
def test_delete_folder_second_exit(
    adapter: ConsoleAdapterProtocol,
    mocker: MockFixture,
):
    folder = Folder(id="1", name="Test", parent_name="parent", parents=["0"])
    confirm_action = mocker.patch.object(adapter, "confirm_action")
    confirm_action.side_effect = [
        True,
        False,
    ]

    action_result = delete_folder(
        folder=folder,
        service=FakeGoogleDriveService(),
        console_adapter=adapter,
    )

    assert action_result == ActionResult(
        folder=folder,
        next_action=FolderActionId.ACTION_FOLDER.value,
    )
    confirm_action.assert_any_call(text=delete_folder_scenario.MESSAGE)
    assert confirm_action.call_count == 2


@pytest.mark.integration
def test_delete_folder_success(
    adapter: ConsoleAdapterProtocol,
    mocker: MockFixture,
):
    folder = Folder(id="2", name="Test", parent_name="parent", parents=["1"])
    previous_folder = Folder(
        id=folder.parents[0],
        name=folder.parent_name,
        parent_name="test name",
        parents=["0"],
    )
    confirm_action = mocker.patch.object(adapter, "confirm_action")
    console_print = mocker.patch.object(adapter, "console_print")

    confirm_action.side_effect = [
        True,
        True,
    ]
    action_result = delete_folder(
        folder=folder,
        service=FakeGoogleDriveService(
            folders=[
                folder,
                previous_folder,
            ]
        ),
        console_adapter=adapter,
    )
    assert action_result == ActionResult(
        folder=previous_folder,
        next_action=FolderActionId.ACTION_FOLDER.value,
    )

    confirm_action.assert_any_call(text=delete_folder_scenario.MESSAGE)
    console_print.assert_any_call(
        message=delete_folder_scenario.SUCCESS,
        color=delete_folder_scenario.COLOR,
    )

    assert len(FakeGoogleDriveService().processing_get_full_information_folders(name=folder.name)) == 0 
    assert confirm_action.call_count == 2


@pytest.mark.integration
def test_delete_folder_without_parent(
    adapter: ConsoleAdapterProtocol,
    mocker: MockFixture,
):
    folder = Folder(id="2", name="Test", parent_name="parent", parents=None)
    confirm_action = mocker.patch.object(adapter, "confirm_action")
    console_print = mocker.patch.object(adapter, "console_print")

    confirm_action.side_effect = [
        True,
        True,
    ]
    action_result = delete_folder(
        folder=folder,
        service=FakeGoogleDriveService(
            folders=[
                folder,
            ]
        ),
        console_adapter=adapter,
    )
    assert action_result == ActionResult(
        folder=None,
        next_action=FolderActionId.MAIN.value,
    )

    confirm_action.assert_any_call(text=delete_folder_scenario.MESSAGE)
    console_print.assert_any_call(
        message=delete_folder_scenario.SUCCESS,
        color=delete_folder_scenario.COLOR,
    )
    assert len(FakeGoogleDriveService().processing_get_full_information_folders(name=folder.name)) == 0 
    assert confirm_action.call_count == 2
