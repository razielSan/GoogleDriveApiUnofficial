import pytest
from pytest_mock import MockerFixture

from google_drive.application.service.google_drive import GoogleDriveService
from google_drive.application.protocol import GoogleDriveApiProtocol


@pytest.mark.unit
def test_delete_folder(
    mocker: MockerFixture,
    mock_api_client: GoogleDriveApiProtocol,
) -> None:
    delete_folder = mocker.patch.object(mock_api_client, "delete_folder")

    service = GoogleDriveService(api_client=mock_api_client)

    test_folder_id = "test id"
    service.delete_folder(folder_id=test_folder_id)
    delete_folder.assert_called_once_with(folder_id=test_folder_id)



