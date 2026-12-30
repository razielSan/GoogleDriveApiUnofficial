import pytest

from google_drive.dto.google_drive import Folder
from google_drive.application.protocol import GoogleDriveApiProtocol
from google_drive.application.api.settings import api_settings
from tests.test_data.paths import NameFolderTest


@pytest.mark.api
@pytest.mark.integration
def test_get_drive_object_metadata(
    api_client: GoogleDriveApiProtocol,
    test_folder: Folder,
)-> None:
    metadata = api_client.get_drive_object_metadata(object_id=test_folder.id)
    assert metadata.name == NameFolderTest.REAL_NAME_FOLDER.value
    assert metadata.mime_type == api_settings.mime_type_folder