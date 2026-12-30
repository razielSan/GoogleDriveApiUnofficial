import pytest

from google_drive.application.service.google_drive import GoogleDriveService
from google_drive.dto.google_drive import DriveObjectMetadata
from google_drive.application.protocol import GoogleDriveApiProtocol


@pytest.mark.unit
def test_get_object_metadata(
    mock_api_client: GoogleDriveApiProtocol,
) -> None:
    service = GoogleDriveService(api_client=mock_api_client)
    expected_result = DriveObjectMetadata(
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
    mock_api_client.get_drive_object_metadata.return_value = expected_result
    metadata = service.get_object_metadata(object_id=expected_result.id)
    assert metadata == expected_result
    mock_api_client.get_drive_object_metadata.assert_called_once_with(
        object_id=expected_result.id
    )
