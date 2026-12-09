from logging import Logger

from google_drive.presentation.settings import ScenarioId, main_scenario
from google_drive.presentation.dispatcher.scenario import SCENARIOS
from google_drive.application.domain.protocol import (
    ConsoleAdapterProtocol,
)
from google_drive.application.domain.abstract import GoogleDriveServiceAbstract
from google_drive.presentation.exception import (
    ScenarioNotFoundError,
    GoogleDrivePresentaionError,
)
from google_drive.presentation.utils.error import handle_scenario_error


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
            selected_scenario = SCENARIOS.get(message, None)
            if selected_scenario is None:
                logger.error(
                    "\nScenario ID %s: scenario was not found",
                    selected_scenario,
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
            exc = handle_scenario_error(error=err)
            console_adapter.console_print(
                message=exc.message,
                color=exc.color,
            )
            if exc.escape:
                return
            continue
