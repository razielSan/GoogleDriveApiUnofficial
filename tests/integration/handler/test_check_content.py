import pytest

from google_drive.presentation.handler.action import check_content
from google_drive.presentation.protocol import ConsoleAdapterProtocol
from google_drive.application.protocol import GoogleDriveServiceAbstract
from google_drive.dto.google_drive import Folder, DriveObjectMetadata, ActionResult
from google_drive.presentation.event import FolderActionId
from google_drive.presentation.settings import check_content_scenario
from google_drive.presentation.utils.show import (
    show_metadata_object,
)
from google_drive.domain.exception import GoogleDriveObjectNotFoundError
from google_drive.presentation.dto.exception import gd_object_not_found_error


@pytest.mark.integration
def test_check_content(
    mock_adapter: ConsoleAdapterProtocol, mock_service: GoogleDriveServiceAbstract
) -> None:
    folder = Folder(id="1", name="name", parent_name="parent name", parents=["0"])
    text = "12345"
    mock_adapter.enter_text.return_value = text
    metadata = DriveObjectMetadata(
        id="123",
        name="test",
        mimeType="image/jpeg",
        size=None,
        parents=None,
        modifiedTime=None,
        createdTime=None,
        webViewLink=None,
        description=None,
        trashed=None,
        shared=None,
        md5Checksum=None,
        capabilities=None,
    )
    mock_service.get_object_metadata.return_value = metadata

    action = check_content(
        folder=folder,
        service=mock_service,
        console_adapter=mock_adapter,
    )

    assert action == ActionResult(
        folder=folder, next_action=FolderActionId.ACTION_FOLDER.value
    )
    mock_service.get_object_metadata.assert_called_once_with(
        object_id=text
    )
    mock_adapter.enter_text.assert_any_call(
        message=check_content_scenario.MESSAGE,
        color=check_content_scenario.COLOR,
    )
    mock_adapter.display.assert_any_call(
        title="Current Folder",
        folders=[folder],
        message_next_display=check_content_scenario.SEPARATOR,
        color_message=check_content_scenario.COLOR,
    )
    mock_adapter.console_print.assert_any_call(
        message=show_metadata_object(metadata=metadata)
    )


@pytest.mark.integration
def test_object_not_found_error(
    mock_adapter: ConsoleAdapterProtocol,
    mock_service: GoogleDriveServiceAbstract,
) -> None:
    folder = Folder(id="1", name="name", parent_name="parent name", parents=["0"])
    mock_adapter.enter_text.return_value = "1"
    mock_service.get_object_metadata.side_effect = [GoogleDriveObjectNotFoundError]

    action = check_content(
        folder=folder,
        service=mock_service,
        console_adapter=mock_adapter,
    )
    assert action == ActionResult(
        folder=folder, next_action=FolderActionId.ACTION_FOLDER.value
    )
    mock_adapter.enter_text.assert_any_call(
        message=check_content_scenario.MESSAGE,
        color=check_content_scenario.COLOR,
    )
    mock_adapter.display.assert_any_call(
        title="Current Folder",
        folders=[folder],
        message_next_display=check_content_scenario.SEPARATOR,
        color_message=check_content_scenario.COLOR,
    )
    mock_adapter.console_print.assert_any_call(
        message=gd_object_not_found_error.message,
        color=gd_object_not_found_error.color,
    )