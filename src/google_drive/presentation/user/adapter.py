from typing import Sequence
from logging import Logger

from beaupy import select, Config, prompt, confirm
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from google_drive.application.api.settings import api_settings
from google_drive.dto.google_drive import Folder, FolderContentPage
from google_drive.presentation.event import FolderActionId
from google_drive.presentation.settings import ScenarioId
from google_drive.presentation.exception import (
    ChoicesEmptyError,
    ChoicesTypeError,
    AdapterTypeError,
)
from google_drive.presentation.user.settings import AdapterSettings
from google_drive.infrastructure.logging.dto import (
    choices_type_error_log_result,
    choices_empty_error_log_result,
    adapter_type_error_log_result,
)
from google_drive.infrastructure.logging.format import write_a_message_to_the_log


class BeaupyConsoleAdapter:
    def __init__(
        self,
        console: Console,
        logger: Logger,
        settings: AdapterSettings,
    ) -> None:
        Config.raise_on_interrupt = True
        Config.raise_on_escape = True
        Config.transient = False
        self._console = console
        self._logger = logger
        self._settings = settings

    def select(
        self,
        choices: Sequence[str],
        pointer: str = ">",
    ) -> str:
        if not isinstance(choices, Sequence) or isinstance(choices, (str, bytes)):
            write_a_message_to_the_log(
                logger=self._logger,
                exception=choices_type_error_log_result,
                context=f"Expected Types Sequence[str]\nReceived Type: {type(choices).__name__}",
            )
            raise ChoicesTypeError

        if not choices:
            write_a_message_to_the_log(
                logger=self._logger,
                exception=choices_empty_error_log_result,
                context=f"Expected Type: Sequence[str]\nReceived Type: {type(choices).__name__}",
            )
            raise ChoicesEmptyError

        if not all(isinstance(choice, str) for choice in choices):
            types_elements = ", ".join(
                sorted({type(element).__name__ for element in choices})
            )
            types_elements = f"Sequence[{types_elements}]"

            write_a_message_to_the_log(
                logger=self._logger,
                exception=choices_type_error_log_result,
                context=f"Expected Type: Sequence[str]\nReceived Type: {types_elements}",
            )
            raise ChoicesTypeError

        def preprocessor(value: str) -> str:
            if value in [FolderActionId.MAIN.value, ScenarioId.EXIT.value]:
                return f"[{self._settings.select_exit_color}]{value}[/{self._settings.select_exit_color}]"
            return f"[{self._settings.select_choiced_color}]{value}[/{self._settings.select_choiced_color}]"

        choiced = select(
            options=choices,
            cursor=pointer,
            cursor_style="cyan",
            preprocessor=preprocessor,
            pagination=True,
        )
        if not isinstance(choiced, str):
            write_a_message_to_the_log(
                logger=self._logger,
                exception=adapter_type_error_log_result,
                context=f"Expected Type: str\nReceived Type: {type(choiced).__name__}",
            )
            raise AdapterTypeError

        return choiced

    def enter_text(
        self,
        message: str,
        color: str = "green",
    ) -> str:
        while True:
            text = prompt(
                prompt=f"[{color}]{message}[/{color}]",
            )
            if not isinstance(text, str):
                write_a_message_to_the_log(
                    logger=self._logger,
                    exception=adapter_type_error_log_result,
                    context=f"Expected Type: str\nReceived Type: {type(text).__name__}",
                )

                raise AdapterTypeError
            if text:
                return text
            self.console_print(
                message="The data must contain at least one character",
                color="red",
            )

    def console_print(
        self,
        message: str,
        color: str = "green",
    ) -> None:
        self._console.print(message, style=color)

    def display_folders(
        self,
        folders: Sequence[Folder],
        title: str = "Found Folders",
    ) -> None:
        table = Table(
            title=title,
        )

        table.add_column("Folder", style="cyan")
        table.add_column("Parent", style="green")
        table.add_column("ID", style="red", no_wrap=True)
        table.add_column("Link", style="blue")

        for folder in folders:
            url = f"{self._settings.url_folders}{folder.id}"

            table.add_row(
                folder.name,
                folder.parent_name or "-",
                folder.id,
                self._settings.tag_open.format(url=url),
            )
        self._console.print(table)

    def display_controls(
        self,
        border_style: str = "#FFFFFF",
    ) -> None:
        self._console.print(
            Panel(
                renderable=self._settings.information_for_exit,
                title=self._settings.exit_title,
                border_style=border_style,
            ),
        )

    def confirm_action(self, text: str) -> bool:

        action = confirm(text)

        if not isinstance(action, bool):
            write_a_message_to_the_log(
                logger=self._logger,
                exception=adapter_type_error_log_result,
                context=f"Expected Type: bool\nReceived Type: {type(action).__name__}",
            )
            raise AdapterTypeError

        return action

    def display(
        self,
        title: str,
        folders: Sequence[Folder],
        message_next_display: str,
        color_message: str,
    ) -> None:
        self.display_folders(folders=folders, title=title)
        self.display_controls()
        self.console_print(
            message=message_next_display,
            color=color_message,
        )

    def display_folder_contents(
        self,
        folders: FolderContentPage,
        title: str = "First Page",
        limit: int = 10,
        empty_value: str = "-",
    ) -> None:
        table = Table(
            title=title,
        )

        table.add_column("Name", style="cyan")
        table.add_column("Type", style="green")
        table.add_column("Size", style="dim")
        table.add_column("ID", style="red", no_wrap=True)
        for content in folders.files[0:limit]:
            type_folder = (
                "folder"
                if content.mime_type == api_settings.mime_type_folder
                else content.mime_type
            )

            table.add_row(
                content.name,
                type_folder,
                content.size if content.size else empty_value,
                content.id,
            )
        if not folders.files:
            table.add_row(
                empty_value,
                empty_value,
                empty_value,
                empty_value,
            )
        self._console.print(table)
