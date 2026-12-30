from typing import List

from google_drive.infrastructure.decorators.error_handling import error_handling
from google_drive.dto.google_drive import Folder
from google_drive.application.protocol import (
    GoogleDriveApiProtocol,
    GoogleDriveServiceAbstract,
)
from google_drive.dto.google_drive import FolderContentPage, DriveObjectMetadata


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
            parent_name=parent_name,
        )

    @error_handling
    def rename_folder(
        self,
        new_name: str,
        folder: Folder,
    ) -> Folder:
        changed_folder = self._api_client.rename_folder(
            new_name=new_name, folder_id=folder.id
        )
        return Folder(
            id=changed_folder.id,
            name=changed_folder.name,
            parents=changed_folder.parents,
            parent_name=folder.parent_name,
        )

    @error_handling
    def delete_folder(
        self,
        folder_id: str,
    ) -> None:
        self._api_client.delete_folder(folder_id=folder_id)

    @error_handling
    def get_information_folder(self, folder_id: str) -> Folder:
        folder = self._api_client.get_information_folder(folder_id=folder_id)
        parent_name = None
        if folder.parents:
            parent_folder = self._api_client.get_information_folder(
                folder_id=folder.parents[0]
            )
            parent_name = parent_folder.name
        return Folder(
            id=folder.id,
            name=folder.name,
            parents=folder.parents,
            parent_name=parent_name,
        )

    @error_handling
    def get_folder_contents(self, folder_id: str) -> FolderContentPage:
        folders = self._api_client.get_folder_contents(folder_id=folder_id)
        return folders

    @error_handling
    def get_object_metadata(self, object_id: str) -> DriveObjectMetadata:
        metadata = self._api_client.get_drive_object_metadata(
            object_id=object_id,
        )
        return metadata
