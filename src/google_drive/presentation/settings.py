from typing import Tuple
from dataclasses import dataclass
from enum import Enum


from google_drive.presentation.event import FolderActionId


class ScenarioId(str, Enum):
    FIND_FOLDER = "find folder"
    EXIT = "exit"


@dataclass(frozen=True)
class ScenarioShow:
    MESSAGE: str
    COLOR: str
    SEPARATOR: str


@dataclass(frozen=True)
class ScenarioSelect:
    MESSAGE: str
    COLOR: str
    CHOICES: Tuple[str, ...]
    POINTER: str
    SEPARATOR: str


@dataclass(frozen=True)
class ScenarioSelectEM:
    MESSAGE: str
    EXIT_MESSAGE: str
    COLOR: str
    CHOICES: Tuple[str, ...]
    POINTER: str
    SEPARATOR: str


@dataclass(frozen=True)
class ScenarioEnter:
    MESSAGE: str
    COLOR: str
    CANCEL: str
    SUCCESS: str
    SEPARATOR: str
    CONFIRMATION_ACTION: str


@dataclass(frozen=True)
class ScenarioEnterCT:
    MESSAGE: str
    COLOR: str
    CANCEL: str
    SUCCESS: str
    SEPARATOR: str
    CONFIRMATION_ACTION: str
    CONFIRMATION_TRANSITION: str


@dataclass(frozen=True)
class ScenarioFindFolder:
    ENTER_FOLDER_MESSAGE: str
    SELECT_FOLDER_MESSAGE: str
    NOT_FOUND_FOLDER_MESSAGE: str
    CHOICES: Tuple[str, ...]
    COLOR: str
    SEPARATOR: str
    POINTER: str


find_folder_scenario = ScenarioFindFolder(
    ENTER_FOLDER_MESSAGE="Folder Search\n\nEnter the folder name",
    SELECT_FOLDER_MESSAGE="Select a folder",
    NOT_FOUND_FOLDER_MESSAGE="Folder {name}: was not found",
    CHOICES=(
        FolderActionId.MAIN.value,
        ScenarioId.EXIT.value,
    ),
    COLOR="#FFFFFF",
    SEPARATOR="-" * 10,
    POINTER=">",
)


main_scenario = ScenarioSelectEM(
    MESSAGE="Select an action",
    EXIT_MESSAGE="Exiting the app was successful",
    CHOICES=(
        ScenarioId.FIND_FOLDER.value,
        ScenarioId.EXIT.value,
    ),
    POINTER=">",
    SEPARATOR="-" * 10,
    COLOR="#FFFFFF",
)


create_folder_scenario = ScenarioEnterCT(
    MESSAGE="Create Folder\n\nEnter the folder name",
    COLOR="#FFFFFF",
    CONFIRMATION_ACTION="A folder will be created - {name}\n\nContinue?",
    CONFIRMATION_TRANSITION="Go to the created folder?",
    CANCEL="folder creation canceled",
    SUCCESS="the folder was successfully created",
    SEPARATOR="-" * 10,
)

action_folder_scenario = ScenarioSelect(
    MESSAGE="Action folder",
    CHOICES=(
        FolderActionId.SHOW_CONTENT_FOLDER.value,
        FolderActionId.CHECK_CONTENT.value,
        FolderActionId.CREATE_FOLDER.value,
        FolderActionId.ADD_CONTENT.value,
        FolderActionId.RENAME_FOLDER.value,
        FolderActionId.DELETE_FOLDER.value,
        FolderActionId.MAIN.value,
        ScenarioId.EXIT.value,
    ),
    POINTER=">",
    SEPARATOR="-" * 10,
    COLOR="#FFFFFF",
)


rename_folder_scenario = ScenarioEnter(
    MESSAGE="Rename Folder\n\nEnter new name folder",
    COLOR="#FFFFFF",
    CONFIRMATION_ACTION="The folder name will be changed - {name}\n\nContinue?",
    CANCEL="folder name change changed",
    SUCCESS="the folder was successfully renamed",
    SEPARATOR="-" * 10,
)

delete_folder_scenario = ScenarioEnter(
    MESSAGE="Delete Folder\n\nThe folder will be deleted\n\nContinue ?",
    COLOR="#FFFFFF",
    CONFIRMATION_ACTION="Confirm the action for the folder - {name}\n\nContinue ?",
    CANCEL="the folder deletion has been cancelled",
    SUCCESS="the folder was deleted",
    SEPARATOR="-" * 10,
)

show_content_folder_scenario = ScenarioShow(
    MESSAGE="the contents of the folder",
    COLOR="#FFFFFF",
    SEPARATOR="-" * 10,
)

check_content_scenario = ScenarioShow(
    MESSAGE="Enter the ID of the required object",
    COLOR="#FFFFFF",
    SEPARATOR="-" * 10,
)