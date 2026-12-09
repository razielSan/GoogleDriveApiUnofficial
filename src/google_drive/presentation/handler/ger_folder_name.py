from google_drive.dto.google_drive import ActionResult
from google_drive.presentation.event import FolderActionId
from google_drive.application.domain.protocol import (
    ConsoleAdapterProtocol,
)
from google_drive.application.domain.abstract import GoogleDriveServiceAbstract
from google_drive.presentation.settings import (
    find_folder_scenario,
)

from google_drive.dto.google_drive import FolderName
from google_drive.presentation.utils.check import get_terminal_exit_action


def get_folder_name(
    service: GoogleDriveServiceAbstract,
    console_adapter: ConsoleAdapterProtocol,
) -> ActionResult:

    while True:
        console_adapter.display_controls()
        console_adapter.console_print(
            message=find_folder_scenario.SEPARATOR, color=find_folder_scenario.COLOR
        )
        folder_name = console_adapter.enter_text(
            message=find_folder_scenario.ENTER_FOLDER_MESSAGE,
            color=find_folder_scenario.COLOR,
        )
        folders = service.processing_get_full_information_folders(
            name=folder_name,
        )
        if folders:
            choices = [
                f"{index}. {choice.parent_name or '-' }/{choice.name}"
                for index, choice in enumerate(folders, start=1)
            ] + find_folder_scenario.CHOICES

            console_adapter.display(
                title="Found Folders",
                folders=folders,
                message_next_display=f"{find_folder_scenario.SEPARATOR}\n"
                f"{find_folder_scenario.SELECT_FOLDER_MESSAGE}\n",
                color_message=find_folder_scenario.COLOR,
            )
            select_folder_name = console_adapter.select(
                pointer=find_folder_scenario.POINTER,
                choices=choices,
            )
            action = get_terminal_exit_action(message=select_folder_name)
            if action:
                return action

            index, name = select_folder_name.split(".", maxsplit=1)
            action_folder = FolderName(
                id=index,
                name=name.strip(),
            )

            for folder in folders:
                if (
                    folder.parent_name is not None
                    and folder.name in select_folder_name
                    and folder.parent_name in select_folder_name
                    and select_folder_name.startswith(f"{action_folder.id}.")
                ):
                    return ActionResult(
                        next_action=FolderActionId.ACTION_FOLDER.value, folder=folder
                    )

        # Если папка не была найдена возращаеся в начало цикла
        console_adapter.console_print(
            message=find_folder_scenario.NOT_FOUND_FOLDER_MESSAGE.format(
                name=folder_name
            ),
            color="red",
        )
