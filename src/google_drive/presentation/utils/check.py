from typing import Optional

from google_drive.presentation.settings import ScenarioId
from google_drive.presentation.event import FolderActionId
from google_drive.dto.google_drive import ActionResult


def get_terminal_exit_action(
    message: str,
) -> Optional[ActionResult]:
    if message == ScenarioId.EXIT.value or message == FolderActionId.MAIN.value:
        return ActionResult(next_action=message, folder=None)
    return None
