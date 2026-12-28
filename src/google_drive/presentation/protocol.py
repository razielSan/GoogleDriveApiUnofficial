from typing import Protocol, Sequence

from google_drive.dto.google_drive import Folder, FolderContentPage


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
        folders: Sequence[Folder],
        title: str = "Found Folders",
    ) -> None:
        ...

    def display_controls(
        self,
        border_style: str = "#FFFFFF",
    ) -> None:
        ...

    def confirm_action(self, text: str) -> bool:
        ...

    def display(
        self,
        title: str,
        folders: Sequence[Folder],
        message_next_display: str,
        color_message: str,
    ) -> None:
        ...


    def display_folder_contents(
        self,
        folders: FolderContentPage,
        title: str = "Current Folder\n\nFirst Page",
    ) -> None:
        ...