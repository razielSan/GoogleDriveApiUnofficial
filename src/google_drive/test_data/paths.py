from enum import Enum


class ActionScenarioTestPath(str, Enum):
    GET_FOLDER_NAME = "google_drive.presentation.scenario.get_folder_name"
    GET_ACTION_HANDLER = "google_drive.presentation.scenario.get_action_handler"


class AdapterTestPath(str, Enum):
    ADAPTER_SELECT = "google_drive.presentation.user.adapter.select"
    PROMPT = "google_drive.presentation.user.adapter.prompt"
    TABLE = "google_drive.presentation.user.adapter.Table"
    CONFIRM = "google_drive.presentation.user.adapter.confirm"
