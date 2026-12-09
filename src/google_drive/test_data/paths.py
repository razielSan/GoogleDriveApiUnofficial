from enum import Enum

class ActionScenarioTestPath(str, Enum):
    GET_FOLDER_NAME = "google_drive.presentation.scenario.get_folder_name"
    GET_ACTION_HANDLER = "google_drive.presentation.scenario.get_action_handler"
