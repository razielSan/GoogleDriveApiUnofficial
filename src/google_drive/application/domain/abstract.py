from abc import ABC, abstractmethod
from typing import List

from google_drive.dto.google_drive import Folder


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
