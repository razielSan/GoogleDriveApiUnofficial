from typing import Protocol, List, Dict
from abc import ABC, abstractmethod

from google_drive.dto.google_drive import Folder, FolderContentPage, DriveObjectMetadata


class GoogleDriveApiProtocol(Protocol):
    def get_full_information_folders(self, name: str) -> List[Folder]:
        ...

    def get_names_folders(self, ids: List[str]) -> Dict[str, str]:
        ...

    def create_folder(self, name: str, parent_id: str) -> Folder:
        ...

    def rename_folder(self, new_name: str, folder_id: str) -> Folder:
        ...

    def delete_folder(self, folder_id: str) -> None:
        ...

    def get_information_folder(self, folder_id: str) -> Folder:
        ...

    def get_folder_contents(
        self,
        folder_id: str,
        page_size: int = 1000,
    ) -> FolderContentPage:
        ...
    
    def get_drive_object_metadata(self, object_id: str) -> DriveObjectMetadata:
        ...


class GoogleDriveServiceAbstract(ABC):
    @abstractmethod
    def processing_get_full_information_folders(
        self,
        name: str,
    ) -> List[Folder]:
        ...

    @abstractmethod
    def create_folder(
        self,
        name: str,
        parent_id: str,
        parent_name: str,
    ) -> Folder:
        ...

    @abstractmethod
    def rename_folder(
        self,
        new_name: str,
        folder: Folder,
    ) -> Folder:
        ...

    @abstractmethod
    def delete_folder(self, folder_id: str) -> None:
        ...

    @abstractmethod
    def get_information_folder(self, folder_id: str) -> Folder:
        ...

    @abstractmethod
    def get_folder_contents(self, folder_id: str) -> FolderContentPage:
        ...

    @abstractmethod
    def get_object_metadata(self, object_id: str) -> DriveObjectMetadata:
            ...
