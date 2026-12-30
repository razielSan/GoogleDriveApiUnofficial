from typing import Optional, Callable

from google_drive.presentation.event import FolderActionId
from google_drive.dto.google_drive import ActionResult
from google_drive.presentation.handler.action import (
    action_folder,
    create_folder,
    rename_folder,
    delete_folder,
    show_content_folder,
    check_content,
)


ActionHandler = Callable[..., ActionResult]

ACTION_HANDLER = {
    FolderActionId.ACTION_FOLDER.value: action_folder,
    FolderActionId.CREATE_FOLDER.value: create_folder,
    FolderActionId.RENAME_FOLDER.value: rename_folder,
    FolderActionId.DELETE_FOLDER.value: delete_folder,
    FolderActionId.SHOW_CONTENT_FOLDER.value: show_content_folder,
    FolderActionId.CHECK_CONTENT.value: check_content,
}


def get_action_handler(action: str) -> Optional[ActionHandler]:
    return ACTION_HANDLER.get(action)
