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
from google_drive.infrastructure.logging.format import write_a_message_to_the_log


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
                    message=main_scenario.EXIT_MESSAGE, color=main_scenario.COLOR
                )
                return
            selected_scenario = get_scenario(scenario_id=message)

            if selected_scenario is None:
                write_a_message_to_the_log(
                    logger=logger,
                    exception=scenario_not_found_error_log_result,
                    context=f"Scenario ID: {message}"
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
                    message=main_scenario.EXIT_MESSAGE,
                    color=main_scenario.COLOR,
                )
                return
        except GoogleDrivePresentaionError as err:
            try:
                exc = handle_scenario_error(error=err)
            except HandlerErrorNotFoundError:
                write_a_message_to_the_log(
                    logger=logger,
                    exception=handler_error_not_found_log_result,
                    context=f"Handler Error {type(err).__name__}: was not found"
                )
                exc = handler_error_not_found

            console_adapter.console_print(
                message=exc.message,
                color=exc.color,
            )
            if exc.escape:
                return

            continue
