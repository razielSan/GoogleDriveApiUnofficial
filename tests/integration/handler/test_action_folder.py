import pytest
from unittest.mock import Mock

from google_drive.presentation.handler.action import action_folder
from google_drive.presentation.settings import ScenarioId
from google_drive.test_data.service import FakeGoogleDriveService
from google_drive.application.domain.protocol import ConsoleAdapterProtocol
from google_drive.presentation.event import FolderActionId
from google_drive.dto.google_drive import Folder
from google_drive.presentation.settings import action_folder_scenario
from google_drive.dto.google_drive import ActionResult


@pytest.mark.integration
@pytest.mark.parametrize(
    "action",
    [
        FolderActionId.CREATE_FOLDER.value,
        FolderActionId.MAIN.value,
        ScenarioId.EXIT.value,
    ],
)
def test_action_folder_success(
    action,
):
    folder = Folder(
        id="1",
        name="Emulator",
        parents=["0"],
        parent_name="Мy disk",
    )

    service = FakeGoogleDriveService(folders=[folder])
    console_adapter = Mock(spec=ConsoleAdapterProtocol)

    console_adapter.select.return_value = action
    action_result = action_folder(
        folder=folder, service=service, console_adapter=console_adapter
    )
    exit_result = ActionResult(
        next_action=action, folder=folder
    )

    assert action_result == exit_result
    assert console_adapter.select.call_count == 1
    
    console_adapter.select.assert_any_call(
        choices=action_folder_scenario.CHOICES,
        pointer=action_folder_scenario.POINTER,
    )
