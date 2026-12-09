from typing import Sequence, List
from logging import Logger

from beaupy import select, Config, prompt, confirm
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from google_drive.dto.google_drive import Folder
from google_drive.presentation.event import FolderActionId
from google_drive.presentation.settings import ScenarioId
from google_drive.presentation.exception import (
    ChoicesEmptyError,
    ChoicesTypeError,
    AdapterTypeError,
)


class BeaupyConsoleAdapter:
    def __init__(self, console: Console, logger: Logger):
        Config.raise_on_interrupt = True
        Config.raise_on_escape = True
        Config.transient = False
        self._console = console
        self._logger = logger

    def select(
        self,
        choices: Sequence[str],
        pointer: str = ">",
    ) -> str:
        if isinstance(choices, (str, bytes)):
            self._logger.warning(
                "Choices %s: Choices must be a sequence of strings", choices
            )
            raise ChoicesTypeError

        if not choices:
            self._logger.warning(
                "Choices: %s: Choices cannot be empty",
                choices,
            )
            raise ChoicesEmptyError

        if not all(isinstance(choice, str) for choice in choices):
            self._logger.warning(
                "Choices %s: All choices must be strings",
                choices,
            )
            raise ChoicesTypeError

        def preprocessor(value: str) -> str:
            if value in [FolderActionId.MAIN.value, ScenarioId.EXIT.value]:
                return f"[red]{value}[/red]"
            return f"[yellow]{value}[/yellow]"

        choiced = select(
            options=choices,
            cursor=pointer,
            cursor_style="cyan",
            preprocessor=preprocessor,
            pagination=True,
        )
        if not isinstance(choiced, str):
            self._logger.warning(
                f"Expected str from BeauPy select, got {type(choiced).__name__}"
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
                self._logger.warning(f"Expected str from BeauPy enter_text, got {type(text).__name__}")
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
        folders: List[Folder],
        title: str = "Found Folders",
    ) -> None:
        table = Table(
            title=title,
        )

        table.add_column("Folder", style="cyan")
        table.add_column("Parent", style="green")
        table.add_column("ID", style="dim")
        table.add_column("Link", style="blue")

        for folder in folders:
            url = f"https://drive.google.com/drive/folders/{folder.id}"

            table.add_row(
                folder.name,
                folder.parent_name or "-",
                folder.id,
                f"[link={url}]Open[/link]",
            )
        self._console.print(table)

    def display_controls(
        self,
    ) -> None:
        self._console.print(
            Panel(
                "[yellow]Ctrl+C[/yellow] - Exit",
                title="Controls",
                border_style="#FFFFFF",
            ),
        )

    def confirm_action(self, text: str) -> bool:

        action = confirm(text)

        if not isinstance(action, bool):
            self._logger.warning(
                f"Expected bool from BeauPy confirm_action, got {type(action).__name__}"
            )
            raise AdapterTypeError

        return action

    def display(
        self,
        title: str,
        folders: List[Folder],
        message_next_display: str,
        color_message: str,
    ) -> None:
        self.display_folders(folders=folders, title=title)
        self.display_controls()
        self.console_print(
            message=message_next_display,
            color=color_message,
        )
