from typing import List, Optional

from google_drive.application.protocol import GoogleDriveServiceAbstract
from google_drive.dto.google_drive import Folder


class FakeGoogleDriveService(GoogleDriveServiceAbstract):
    def __init__(
        self,
        folders: Optional[List[Folder]] = None,
    ) -> None:
        self._folders = list(folders) if folders else []

    def processing_get_full_information_folders(self, name: str) -> List[Folder]:
        return [folder for folder in self._folders if folder.name == name]

    def create_folder(self, name: str, parent_id: str, parent_name: str) -> Folder:
        create_id = int(parent_id)
        folder = Folder(
            id=str(create_id + 1),
            name=name,
            parents=[parent_id],
            parent_name=parent_name,
        )
        self._folders.append(folder)
        return folder

    def rename_folder(self, new_name: str, folder: Folder) -> Folder:
        changed_folder = Folder(
            name=new_name,
            parents=folder.parents,
            parent_name=folder.parent_name,
            id=folder.id,
        )
        self._folders.remove(folder)
        self._folders.append(changed_folder)
        return changed_folder

    def delete_folder(
        self,
        folder_id: str,
    ) -> None:
        self._folders = [folder for folder in self._folders if folder.id != folder_id]

    def get_information_folder(
        self,
        folder_id: str,
    ) -> Folder:
        for folder in self._folders:
            if folder_id == folder.id:
                return folder




