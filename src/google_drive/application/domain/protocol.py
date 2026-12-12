from typing import Protocol, List, Dict, Sequence

from google_drive.dto.google_drive import Folder


class GoogleDriveApiProtocol(Protocol):
    def get_full_information_folders(self, name: str) -> List[Folder]:
        ...

    def get_names_folders(self, ids: List[str]) -> Dict[str, str]:
        ...

    def create_folder(self, name: str, parent_id: str) -> Folder:
        ...

    def rename_folder(self, new_name: str, folder_id: str) -> Folder:
        ...

class ConsoleAdapterProtocol(Protocol):
    def select(
        self,
        choices: Sequence[str],
        pointer: str = ">",
    ) -> str:
        ...

    def enter_text(
        self,
        message: str,
        color: str = "green",
    ) -> str:
        ...

    def console_print(
        self,
        message: str,
        color: str = "green",
    ) -> None:
        ...

    def display_folders(
        self,
        folders: List[Folder],
        title: str = "Found Folders",
    ) -> None:
        ...

    def display_controls(
        self,
        border_style: str="#FFFFFF",
    ) -> None:
        ...

    def confirm_action(self, text: str) -> bool:
        ...

    def display(
        self,
        title: str,
        folders: List[Folder],
        message_next_display: str,
        color_message: str,
    ) -> None:
        ...
