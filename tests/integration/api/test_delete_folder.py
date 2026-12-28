import pytest

from google_drive.application.protocol import GoogleDriveApiProtocol
from googleapiclient.errors import HttpError
from google_drive.dto.google_drive import Folder


@pytest.mark.api
@pytest.mark.integration
def test_delete_folder(
    api_client: GoogleDriveApiProtocol,
    deleted_folder: Folder,
):
    api_client.delete_folder(folder_id=deleted_folder.id)

    with pytest.raises(HttpError) as exc_info:
        api_client.get_information_folder(folder_id=deleted_folder.id)

    assert exc_info.value.resp.status == 404


@pytest.mark.api
@pytest.mark.integration
def test_delete_folder_not_found_error(
    api_client: GoogleDriveApiProtocol,
):
    with pytest.raises(HttpError) as exc_info:
        api_client.get_information_folder(folder_id="Test Id")

    assert exc_info.value.resp.status == 404