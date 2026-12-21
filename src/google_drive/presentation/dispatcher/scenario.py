from typing import Optional, Type

from google_drive.presentation.settings import ScenarioId
from google_drive.presentation.scenario import ActionFolderScenario


SCENARIOS = {
    ScenarioId.FIND_FOLDER.value: ActionFolderScenario,
}


def get_scenario(scenario_id: str) -> Optional[Type[ActionFolderScenario]]:
    return SCENARIOS.get(scenario_id, None)
