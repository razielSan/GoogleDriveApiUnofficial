from logging import Logger

from google_drive.presentation.settings import ScenarioId, main_scenario
from google_drive.presentation.dispatcher.scenario import get_scenario
from google_drive.presentation.protocol import ConsoleAdapterProtocol
from google_drive.application.protocol import GoogleDriveServiceAbstract
from google_drive.presentation.exception import (
    ScenarioNotFoundError,
    GoogleDrivePresentaionError,
    HandlerErrorNotFoundError
)
from google_drive.presentation.utils.error import handle_scenario_error
from google_drive.infrastructure.logging.dto import (
    scenario_not_found_error_log_result,
    handler_error_not_found_log_result,
)
from google_drive.presentation.dto.exception import handler_error_not_found


def start_main_cycle(
    service: GoogleDriveServiceAbstract,
    console_adapter: ConsoleAdapterProtocol,
    logger: Logger,
) -> None:
    while True:
        try:
            console_adapter.display_controls()
            console_adapter.console_print(
                message=f"{main_scenario.SEPARATOR}\n{main_scenario.MESSAGE}\n",
                color=main_scenario.COLOR,
            )
            message = console_adapter.select(
                choices=main_scenario.CHOICES,
                pointer=main_scenario.POINTER,
            )
            if message == ScenarioId.EXIT.value:
                console_adapter.console_print(
                    message="Exiting the app was successful", color="yellow"
                )
                return
            selected_scenario = get_scenario(scenario_id=message)

            if selected_scenario is None:
                logger.error(
                    "%s: %s\nScenario ID: %s",
                    scenario_not_found_error_log_result.code,
                    scenario_not_found_error_log_result.message,
                    message,
                )
                raise ScenarioNotFoundError
            scenario = selected_scenario(
                service=service,
                logger=logger,
                console_adapter=console_adapter,
            )
            action = scenario.run()
            if action.next_action == ScenarioId.EXIT.value:
                console_adapter.console_print(
                    message="Exiting the app was successful",
                    color="yellow",
                )
                return
        except GoogleDrivePresentaionError as err:
            try:
                exc = handle_scenario_error(error=err)
            except HandlerErrorNotFoundError:
                logger.warning(
                    "%s: %s\nHandler Error %s: was not found",
                    handler_error_not_found_log_result.code,
                    handler_error_not_found_log_result.message,
                    type(err).__name__,
                )
                exc = handler_error_not_found

            console_adapter.console_print(
                message=exc.message,
                color=exc.color,
            )
            if exc.escape:
                return

            continue
