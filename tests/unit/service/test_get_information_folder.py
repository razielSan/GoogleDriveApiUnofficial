import pytest
from pytest_mock import MockerFixture

from google_drive.application.service.google_drive import GoogleDriveService
from google_drive.application.protocol import GoogleDriveApiProtocol
from google_drive.dto.google_drive import Folder


@pytest.mark.unit
def test_get_information_folder(
    mocker: MockerFixture,
    mock_api_client: GoogleDriveApiProtocol,
) -> None:
    folder = Folder(id="2", name="Tests", parents=["1"], parent_name="My folder")
    parent_folder = Folder(
        id=folder.parents[0],
        name=folder.parent_name,
        parents=["0"],
        parent_name="parent name",
    )
    get_information_folder = mocker.patch.object(
        mock_api_client, "get_information_folder"
    )

    get_information_folder.side_effect = [folder, parent_folder]
    service = GoogleDriveService(api_client=mock_api_client)

    action_result = service.get_information_folder(folder_id=folder.id)
    assert action_result == folder
    get_information_folder.assert_any_call(folder_id=folder.id)
    get_information_folder.assert_any_call(
        folder_id=folder.parents[0],
    )
    assert get_information_folder.call_count == 2


@pytest.mark.parametrize(
    "folder",
    [
        Folder(id="1", name="test", parents=None, parent_name=None),
        Folder(id="1", name="test", parents=[], parent_name=None),
    ],
)
@pytest.mark.unit
def test_get_information_folder_not_parent(
    mocker: MockerFixture,
    mock_api_client: GoogleDriveApiProtocol,
    folder: Folder,
) -> None:
    expected_folder = Folder(
        id=folder.id,
        name=folder.name,
        parents=folder.parents,
        parent_name=None,
    )
    get_information_folder = mocker.patch.object(
        mock_api_client,
        "get_information_folder",
    )

    get_information_folder.return_value = folder
    service = GoogleDriveService(api_client=mock_api_client)
    action_folder = service.get_information_folder(folder_id=folder.id)
    assert action_folder == expected_folder
