from logging import Logger

from google_drive.domain.exception import (
    GoogleDriveError,
)
from google_drive.dto.google_drive import ActionResult
from google_drive.presentation.handler import get_action_handler
from google_drive.presentation.settings import ScenarioId
from google_drive.presentation.event import FolderActionId
from google_drive.presentation.protocol import ConsoleAdapterProtocol
from google_drive.application.protocol import GoogleDriveServiceAbstract
from google_drive.presentation.exception import (
    HandlerNotFoundError,
    GoogleDrivePresentaionError,
)
from google_drive.presentation.utils.check import get_terminal_exit_action
from google_drive.presentation.handler.ger_folder_name import get_folder_name
from google_drive.presentation.utils.error import handle_scenario_error
from google_drive.presentation.dto.exception import handler_not_found_error
from google_drive.infrastructure.logging.dto import handler_not_found_error_log_result
from google_drive.infrastructure.logging.format import write_a_message_to_the_log

class ActionFolderScenario:
    def __init__(
        self,
        service: GoogleDriveServiceAbstract,
        console_adapter: ConsoleAdapterProtocol,
        logger: Logger,
    ) -> None:
        self._service = service
        self._logger = logger
        self._console_adapter = console_adapter

    def run(self) -> ActionResult:
        try:
            action_result = get_folder_name(
                service=self._service,
                console_adapter=self._console_adapter,
            )
            action = get_terminal_exit_action(message=action_result.next_action)
            if action:
                return action
        except (GoogleDrivePresentaionError, GoogleDriveError) as error:
            exc = handle_scenario_error(error=error)
            self._console_adapter.console_print(
                message=exc.message,
                color=exc.color,
            )
            if exc.escape:
                return ActionResult(
                    next_action=ScenarioId.EXIT.value,
                    folder=None,
                )
            return ActionResult(
                next_action=FolderActionId.MAIN.value,
                folder=None,
            )

        while True:
            try:
                handler = get_action_handler(action=action_result.next_action)
                if handler is None:
                    write_a_message_to_the_log(
                        logger=self._logger,
                        exception=handler_not_found_error_log_result,
                        context=f"FolderActionId: {action_result.next_action}"
                    )
                    raise HandlerNotFoundError
                folder = handler(
                    folder=action_result.folder,
                    service=self._service,
                    console_adapter=self._console_adapter,
                )
                action = get_terminal_exit_action(
                    message=folder.next_action,
                )


                # Если пользователь ввел одну из кнопок выхода то выходим из сценария
                if action:
                    return action

                action_result = folder
            except HandlerNotFoundError:
                self._console_adapter.console_print(
                    message=handler_not_found_error.message,
                    color=handler_not_found_error.color,
                )

                # если не найден action folder то выходим из сценария
                if action_result.next_action == FolderActionId.ACTION_FOLDER.value:
                    return ActionResult(
                        next_action=FolderActionId.MAIN.value, folder=None
                    )

                action_result = ActionResult(
                    folder=action_result.folder,
                    next_action=FolderActionId.ACTION_FOLDER.value,
                )
                continue
            except (GoogleDriveError, GoogleDrivePresentaionError) as error:
                exc = handle_scenario_error(error=error)
                self._console_adapter.console_print(
                    message=exc.message,
                    color=exc.color,
                )
                if exc.escape:
                    return ActionResult(
                        next_action=ScenarioId.EXIT.value,
                        folder=None,
                    )
                action_result.next_action = FolderActionId.ACTION_FOLDER.value
                continue
