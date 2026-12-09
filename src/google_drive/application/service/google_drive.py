from typing import List

from google_drive.infrastructure.decorators.error_handling import error_handling
from google_drive.application.domain.protocol import GoogleDriveApiProtocol
from google_drive.dto.google_drive import Folder
from google_drive.application.domain.abstract import GoogleDriveServiceAbstract


class GoogleDriveService(GoogleDriveServiceAbstract):
    def __init__(
        self,
        api_client: GoogleDriveApiProtocol,
    ) -> None:
        self._api_client: GoogleDriveApiProtocol = api_client

    @error_handling
    def processing_get_full_information_folders(
        self,
        name: str,
    ) -> List[Folder]:
        folders = self._api_client.get_full_information_folders(name=name)
        return folders

    @error_handling
    def create_folder(
        self,
        name: str,
        parent_id: str,
        parent_name: str,
    ) -> Folder:
        folder = self._api_client.create_folder(name=name, parent_id=parent_id)
        return Folder(
            id=folder.id,
            name=folder.name,
            parents=folder.parents,
            parent_name=parent_name
        )

    @error_handling
    def rename_folder(
        self,
        new_name: str,
        folder: Folder,
    ) -> Folder:
        changed_folder = self._api_client.rename_folder(new_name=new_name, folder_id=folder.id)
        return Folder(
            id=changed_folder.id,
            name=changed_folder.name,
            parents=changed_folder.parents,
            parent_name=folder.parent_name
        )

