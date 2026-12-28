import pytest

from google_drive.application.protocol import GoogleDriveApiProtocol
from googleapiclient.errors import HttpError
from google_drive.dto.google_drive import Folder


@pytest.mark.api
@pytest.mark.integration
def test_get_information_folder(
    api_client: GoogleDriveApiProtocol,
    test_folder: Folder,
)-> None:
    folder = api_client.get_information_folder(folder_id=test_folder.id)
    assert folder.id == test_folder.id
    assert folder.name == test_folder.name
    assert folder.parents == test_folder.parents
    assert folder.parent_name is None


@pytest.mark.api
@pytest.mark.integration
def test_get_information_folder_not_found_error(
    api_client: GoogleDriveApiProtocol,
):
    with pytest.raises(HttpError) as exc_info:
        api_client.get_information_folder(folder_id="Test Id")

    assert exc_info.value.resp.status == 404