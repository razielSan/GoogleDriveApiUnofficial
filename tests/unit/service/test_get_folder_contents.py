import pytest

from google_drive.application.protocol import GoogleDriveApiProtocol
from google_drive.application.service.google_drive import GoogleDriveService
from google_drive.dto.google_drive import FolderContentPage


@pytest.mark.unit
def test_get_folder_contents(
    mock_api_client: GoogleDriveApiProtocol,
) -> None:
    folder_id = "1"
    expected_contents = FolderContentPage(
        files=[],
        next_page_token=None
    )
    mock_api_client.get_folder_contents.return_value = expected_contents
    service = GoogleDriveService(api_client=mock_api_client)
    contents = service.get_folder_contents(folder_id=folder_id)
    assert contents == expected_contents
    mock_api_client.get_folder_contents.assert_called_once_with(
        folder_id=folder_id,
    )
