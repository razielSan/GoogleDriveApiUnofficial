from google_drive.presentation.settings import ScenarioId

from google_drive.presentation.scenario import ActionFolderScenario

SCENARIOS = {
    ScenarioId.FIND_FOLDER.value: ActionFolderScenario,
}