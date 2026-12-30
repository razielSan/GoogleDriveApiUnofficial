from enum import Enum


class FolderActionId(str, Enum):
    FIND_FOLDER = "find folder"
    ACTION_FOLDER = "action folder"
    CREATE_FOLDER = "create folder"
    CHECK_CONTENT = "check content"
    ADD_CONTENT = "add content"
    RENAME_FOLDER = "rename folder"
    SHOW_CONTENT_FOLDER = "show content folder"
    DELETE_FOLDER = "delete folder"
    MAIN = "main menu"
