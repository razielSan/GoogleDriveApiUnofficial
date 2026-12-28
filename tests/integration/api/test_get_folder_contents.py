import pytest

from google_drive.dto.google_drive import Folder
from google_drive.application.protocol import GoogleDriveApiProtocol
from google_drive.application.api.settings import api_settings


@pytest.mark.api
@pytest.mark.integration
def test_get_folder_contents(
    api_client: GoogleDriveApiProtocol,
    test_folder: Folder,
)-> None:
    contents = api_client.get_folder_contents(folder_id=test_folder.id)

    assert contents.next_page_token is None
    assert len(contents.files) == 0
    
    created_name = "New folder"
    created_folder = api_client.create_folder(name=created_name, parent_id=test_folder.id)

    contents = api_client.get_folder_contents(folder_id=test_folder.id)
    assert contents.next_page_token is None
    assert len(contents.files) == 1
    content = contents.files[0]
    
    assert content.id == created_folder.id
    assert content.mime_type == api_settings.mime_type_folder
    assert content.name == created_folder.name
    assert content.size is None

    api_client.delete_folder(folder_id=created_folder.id)