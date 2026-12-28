from enum import Enum


class NameFolderTest(str, Enum):
    TEST_NAME = "Test Folder Name"
    REAL_NAME_FOLDER = "Test Data"


class ActionScenarioTestPath(str, Enum):
    GET_FOLDER_NAME = "google_drive.presentation.scenario.get_folder_name"
    GET_ACTION_HANDLER = "google_drive.presentation.scenario.get_action_handler"
    GET_TERMINAL_EXIT_ACTION = "google_drive.presentation.scenario.get_terminal_exit_action"


class MainHandlerTestPath(str, Enum):
    GET_SCENARIO = "google_drive.presentation.handler.main.get_scenario"
    HANDLE_SCENARIO_ERROR = (
        "google_drive.presentation.handler.main.handle_scenario_error"
    )


class AdapterTestPath(str, Enum):
    ADAPTER_SELECT = "google_drive.presentation.user.adapter.select"
    PROMPT = "google_drive.presentation.user.adapter.prompt"
    TABLE = "google_drive.presentation.user.adapter.Table"
    CONFIRM = "google_drive.presentation.user.adapter.confirm"
