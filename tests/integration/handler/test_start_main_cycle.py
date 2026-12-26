import logging
from unittest.mock import Mock
from typing import Type

import pytest
from pytest_mock import MockFixture

from google_drive.presentation.handler.main import start_main_cycle
from google_drive.presentation.settings import main_scenario
from google_drive.presentation.settings import ScenarioId
from google_drive.presentation.protocol import ConsoleAdapterProtocol
from google_drive.dto.google_drive import ActionResult
from google_drive.presentation.exception import (
    AdapterTypeError,
    ChoicesEmptyError,
    ChoicesTypeError,
    ScenarioNotFoundError,
    PydanticValidationError,
    GoogleDrivePresentaionError,
    HandlerErrorNotFoundError,
)
from google_drive.infrastructure.logging.dto import (
    scenario_not_found_error_log_result,
    handler_error_not_found_log_result,
)
from google_drive.presentation.dto.exception import (
    scenario_not_found_error,
    adapter_type_error,
    choices_empty_error,
    choices_type_error,
    pydantic_validation_error,
    handler_error_not_found,
    ExceptionResult,
)
from tests.test_data.service import FakeGoogleDriveService
from tests.test_data.paths import MainHandlerTestPath, ActionScenarioTestPath
from tests.test_data.safety import sensitivity_check, sensitivity_check_log


@pytest.mark.integration
def test_start_main_cycle_exit_after_select(
    logger: logging.Logger,
) -> None:
    console_adapter = Mock(spec=ConsoleAdapterProtocol)

    # start_main_cycle
    console_adapter.select.return_value = ScenarioId.EXIT.value

    start_main_cycle(
        service=FakeGoogleDriveService(
            folders=None,
        ),
        console_adapter=console_adapter,
        logger=logger,
    )

    console_adapter.select.assert_any_call(
        choices=main_scenario.CHOICES,
        pointer=main_scenario.POINTER,
    )
    console_adapter.console_print.assert_any_call(
        message=main_scenario.EXIT_MESSAGE, color=main_scenario.COLOR
    )


@pytest.mark.integration
def test_start_main_cycle_one_cycle(
    logger: logging.Logger,
    mocker: MockFixture,
) -> None:
    console_adapter = Mock(spec=ConsoleAdapterProtocol)

    # start_main_cycle
    console_adapter.select.return_value = ScenarioId.FIND_FOLDER.value

    # action folder scenario
    mock_get_folder_name = mocker.patch(
        ActionScenarioTestPath.GET_FOLDER_NAME.value,
        return_value=ActionResult(next_action=ScenarioId.EXIT.value, folder=None),
    )

    start_main_cycle(
        service=FakeGoogleDriveService(
            folders=None,
        ),
        console_adapter=console_adapter,
        logger=logger,
    )

    mock_get_folder_name.assert_called()
    console_adapter.console_print.assert_any_call(
        message=main_scenario.EXIT_MESSAGE, color=main_scenario.COLOR
    )
    console_adapter.select.assert_any_call(
        choices=main_scenario.CHOICES,
        pointer=main_scenario.POINTER,
    )


@pytest.mark.integration
def test_start_main_cycle_scenario_not_found(
    logger: logging.Logger, mocker: MockFixture, caplog: pytest.LogCaptureFixture
) -> None:
    console_adapter = Mock(spec=ConsoleAdapterProtocol)

    # start_main_cycle
    console_adapter.select.side_effect = [
        ScenarioId.FIND_FOLDER.value,
        ScenarioId.EXIT.value,
    ]
    mock_get_scenario = mocker.patch(
        MainHandlerTestPath.GET_SCENARIO.value, return_value=None
    )

    start_main_cycle(
        service=FakeGoogleDriveService(
            folders=None,
        ),
        console_adapter=console_adapter,
        logger=logger,
    )

    mock_get_scenario.assert_called_once_with(scenario_id=ScenarioId.FIND_FOLDER.value)
    console_adapter.console_print.assert_any_call(
        message=scenario_not_found_error.message, color=scenario_not_found_error.color
    )
    console_adapter.console_print.assert_any_call(
        message=main_scenario.EXIT_MESSAGE, color=main_scenario.COLOR
    )

    sensitivity_check_log(
        caplog=caplog,
        exc_log_result=scenario_not_found_error_log_result,
        log_level=logging.ERROR
    )
    sensitivity_check(text=caplog.text)
    assert console_adapter.select.call_count == 2


@pytest.mark.integration
@pytest.mark.parametrize(
    "exception, error_result",
    [
        (ScenarioNotFoundError, scenario_not_found_error),
        (AdapterTypeError, adapter_type_error),
        (ChoicesEmptyError, choices_empty_error),
        (ChoicesTypeError, choices_type_error),
        (PydanticValidationError, pydantic_validation_error),
    ],
)
def test_start_main_cycle_presentation_exceptions(
    logger: logging.Logger,
    exception: Type[GoogleDrivePresentaionError],
    error_result: ExceptionResult,
):
    console_adapter = Mock(spec=ConsoleAdapterProtocol)

    # start_main_cycle
    console_adapter.select.side_effect = [
        exception,
        ScenarioId.EXIT.value,
    ]

    start_main_cycle(
        service=FakeGoogleDriveService(
            folders=None,
        ),
        console_adapter=console_adapter,
        logger=logger,
    )

    console_adapter.console_print.assert_any_call(
        message=error_result.message, color=error_result.color
    )
    assert console_adapter.select.call_count == 2
    console_adapter.console_print.assert_any_call(
        message=main_scenario.EXIT_MESSAGE, color=main_scenario.COLOR
    )


@pytest.mark.integration
def test_start_main_cycle_handler_error_not_found(
    logger: logging.Logger,
    mocker: MockFixture,
    caplog: pytest.LogCaptureFixture,
):
    console_adapter = Mock(spec=ConsoleAdapterProtocol)

    # start_main_cycle
    console_adapter.select.side_effect = [
        ScenarioNotFoundError,
        ScenarioId.EXIT.value,
    ]

    mock_handle_scenario_error = mocker.patch(
        MainHandlerTestPath.HANDLE_SCENARIO_ERROR.value,
        side_effect=HandlerErrorNotFoundError,
    )

    finish_cycle = start_main_cycle(
        service=FakeGoogleDriveService(
            folders=None,
        ),
        console_adapter=console_adapter,
        logger=logger,
    )

    assert finish_cycle is None

    assert handler_error_not_found_log_result.code in caplog.text
    assert handler_error_not_found_log_result.message in caplog.text

    assert console_adapter.select.call_count == 2

    mock_handle_scenario_error.assert_called()
    console_adapter.console_print.assert_any_call(
        message=handler_error_not_found.message, color=handler_error_not_found.color
    )
    sensitivity_check_log(
        caplog=caplog,
        exc_log_result=handler_error_not_found_log_result,
        log_level=handler_error_not_found_log_result.log_level,
    )
    sensitivity_check(text=caplog.text)
