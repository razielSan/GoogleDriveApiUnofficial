import logging
from unittest.mock import Mock
from typing import Union

import pytest
from pytest_mock import MockFixture


from google_drive.dto.google_drive import Folder
from google_drive.dto.google_drive import ActionResult
from google_drive.presentation.scenario import ActionFolderScenario
from google_drive.presentation.event import FolderActionId
from google_drive.presentation.settings import ScenarioId
from google_drive.presentation.protocol import ConsoleAdapterProtocol
from google_drive.domain.exception import (
    GoogleDrivePermissionError,
    GoogleDriveNotFoundError,
    GoogleDriveApiError,
    GoogleDriveConnectionError,
    GoogleDriveError,
)
from google_drive.presentation.exception import (
    ChoicesEmptyError,
    ChoicesTypeError,
    AdapterTypeError,
    PydanticValidationError,
    GoogleDrivePresentaionError,
)
from google_drive.presentation.dto.exception import (
    gd_api_error,
    gd_connection_error,
    gd_not_found_error,
    gd_permission_error,
    choices_type_error,
    choices_empty_error,
    adapter_type_error,
    pydantic_validation_error,
)
from google_drive.presentation.dto.exception import handler_not_found_error
from google_drive.presentation.handler import create_folder, action_folder
from google_drive.presentation.dto.exception import ExceptionResult
from google_drive.infrastructure.logging.dto import handler_not_found_error_log_result
from tests.test_data.safety import sensitivity_check, sensitivity_check_log
from tests.test_data.paths import ActionScenarioTestPath
from tests.test_data.service import FakeGoogleDriveService


@pytest.mark.integration
@pytest.mark.parametrize(
    "exception, expected_result",
    [
        (
            GoogleDrivePermissionError(),
            gd_permission_error,
        ),
        (
            GoogleDriveNotFoundError(),
            gd_not_found_error,
        ),
    ],
)
def test_exception_get_folder_name_and_exit(
    mocker: MockFixture,
    exception: GoogleDriveError,
    expected_result: ExceptionResult,
):
    service = FakeGoogleDriveService()
    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    logger = logging.getLogger()

    # get_folder_name
    get_folder_name_mock = mocker.patch(
        ActionScenarioTestPath.GET_FOLDER_NAME.value,
        side_effect=exception,
    )

    scenario = ActionFolderScenario(
        service=service,
        console_adapter=console_adapter,
        logger=logger,
    )

    exit_result = ActionResult(
        next_action=ScenarioId.EXIT.value,
        folder=None,
    )

    action = scenario.run()

    assert action == exit_result

    get_folder_name_mock.assert_called_once_with(
        service=service,
        console_adapter=console_adapter,
    )
    console_adapter.console_print.assert_any_call(
        message=expected_result.message, color=expected_result.color
    )


@pytest.mark.integration
@pytest.mark.parametrize(
    "exception, expected_result",
    [
        (GoogleDriveConnectionError(), gd_connection_error),
        (GoogleDriveApiError(), gd_api_error),
        (ChoicesEmptyError(), choices_empty_error),
        (ChoicesTypeError(), choices_type_error),
        (AdapterTypeError(), adapter_type_error),
        (PydanticValidationError(), pydantic_validation_error),
    ],
)
def test_exception_get_folder_name_and_return_main_menu(
    mocker: MockFixture,
    exception: Union[GoogleDrivePresentaionError, GoogleDriveError],
    expected_result: ExceptionResult,
) -> None:
    service = FakeGoogleDriveService()
    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    logger = logging.getLogger()

    # get_folder_name
    get_folder_name_mock = mocker.patch(
        ActionScenarioTestPath.GET_FOLDER_NAME.value,
        side_effect=exception,
    )

    scenario = ActionFolderScenario(
        service=service,
        console_adapter=console_adapter,
        logger=logger,
    )

    exit_result = ActionResult(
        next_action=FolderActionId.MAIN.value,
        folder=None,
    )

    action = scenario.run()

    assert action == exit_result
    get_folder_name_mock.assert_called_once_with(
        service=service,
        console_adapter=console_adapter,
    )
    console_adapter.console_print.assert_any_call(
        message=expected_result.message, color=expected_result.color
    )


@pytest.mark.integration
def test_exception_handler_not_found_and_return_main_menu(
    mocker: MockFixture, caplog: pytest.LogCaptureFixture
) -> None:
    folder = Folder(id="1", name="Test", parents=["0"], parent_name="My disk")
    service = FakeGoogleDriveService()
    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    logger = logging.getLogger()

    # get_folder_name
    get_folder_name_mock = mocker.patch(
        ActionScenarioTestPath.GET_FOLDER_NAME.value,
        return_value=ActionResult(
            next_action=FolderActionId.ACTION_FOLDER.value, folder=folder
        ),
    )

    # action scenario
    get_action_handler = mocker.patch(
        ActionScenarioTestPath.GET_ACTION_HANDLER.value, return_value=None
    )

    scenario = ActionFolderScenario(
        service=service,
        console_adapter=console_adapter,
        logger=logger,
    )

    main_result = ActionResult(
        next_action=FolderActionId.MAIN.value,
        folder=None,
    )

    action = scenario.run()

    assert action == main_result

    sensitivity_check(text=caplog.text)
    sensitivity_check_log(
        caplog=caplog,
        exc_log_result=handler_not_found_error_log_result,
        log_level="ERROR"
    )

    get_folder_name_mock.assert_called_once_with(
        service=service,
        console_adapter=console_adapter,
    )
    get_action_handler.assert_called()
    console_adapter.console_print.assert_any_call(
        message=handler_not_found_error.message,
        color=handler_not_found_error.color,
    )


@pytest.mark.integration
def test_exception_handler_not_found_and_go_action_folder(
    mocker: MockFixture,
    caplog: pytest.LogCaptureFixture,
) -> None:
    folder = Folder(id="1", name="Test", parents=["0"], parent_name="My disk")
    service = FakeGoogleDriveService()
    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    logger = logging.getLogger()

    # get_folder_name
    get_folder_name_mock = mocker.patch(
        ActionScenarioTestPath.GET_FOLDER_NAME.value,
        return_value=ActionResult(
            next_action=FolderActionId.CREATE_FOLDER.value, folder=folder
        ),
    )

    # action folder scenario

    get_action_handler = mocker.patch(
        ActionScenarioTestPath.GET_ACTION_HANDLER.value,
        side_effect=[None, create_folder, action_folder],
    )

    # create folder
    console_adapter.enter_text.return_value = "test"
    console_adapter.confirm_action.return_value = False

    # action folder
    console_adapter.select.return_value = FolderActionId.MAIN.value

    scenario = ActionFolderScenario(
        service=service,
        console_adapter=console_adapter,
        logger=logger,
    )

    main_result = ActionResult(
        next_action=FolderActionId.MAIN.value,
        folder=None,
    )

    action = scenario.run()

    assert action.next_action == main_result.next_action

    assert console_adapter.enter_text.call_count >= 1
    assert console_adapter.confirm_action.call_count >= 1
    assert console_adapter.select.call_count >= 1

    sensitivity_check(text=caplog.text)
    sensitivity_check_log(
        caplog=caplog,
        exc_log_result=handler_not_found_error_log_result,
        log_level="ERROR"
    )

    get_folder_name_mock.assert_called_once_with(
        service=service,
        console_adapter=console_adapter,
    )

    console_adapter.console_print.assert_any_call(
        message=handler_not_found_error.message,
        color=handler_not_found_error.color,
    )
    get_action_handler.assert_called()


@pytest.mark.integration
@pytest.mark.parametrize(
    "exception, expected_result",
    [
        (GoogleDrivePermissionError(), gd_permission_error),
        (GoogleDriveNotFoundError(), gd_not_found_error),
    ],
)
def test_exception_by_action_handler_and_exit(
    mocker: MockFixture,
    exception: GoogleDriveError,
    expected_result: ExceptionResult,
) -> None:
    folder = Folder(id="1", name="Test", parents=["0"], parent_name="My disk")
    service = FakeGoogleDriveService()
    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    logger = logging.getLogger()

    # get_folder_name
    get_folder_name_mock = mocker.patch(
        ActionScenarioTestPath.GET_FOLDER_NAME.value,
        return_value=ActionResult(
            next_action=FolderActionId.ACTION_FOLDER.value, folder=folder
        ),
    )

    # action folder
    console_adapter.select.side_effect = exception

    scenario = ActionFolderScenario(
        service=service,
        console_adapter=console_adapter,
        logger=logger,
    )

    exit_result = ActionResult(
        next_action=ScenarioId.EXIT.value,
        folder=None,
    )

    action = scenario.run()

    assert action == exit_result
    assert console_adapter.select.call_count >= 1

    get_folder_name_mock.assert_called_once_with(
        service=service,
        console_adapter=console_adapter,
    )
    console_adapter.console_print.assert_any_call(
        message=expected_result.message, color=expected_result.color
    )


@pytest.mark.integration
@pytest.mark.parametrize(
    "exception, expected_result",
    [
        (GoogleDriveConnectionError(), gd_connection_error),
        (GoogleDriveApiError(), gd_api_error),
        (ChoicesEmptyError(), choices_empty_error),
        (ChoicesTypeError(), choices_type_error),
        (AdapterTypeError(), adapter_type_error),
        (PydanticValidationError(), pydantic_validation_error),
    ],
)
def test_exception_by_action_handler_and_retry(
    mocker: MockFixture,
    exception: Union[GoogleDriveError, GoogleDrivePresentaionError],
    expected_result: ExceptionResult,
) -> None:
    folder = Folder(id="1", name="Test", parents=["0"], parent_name="My disk")
    service = FakeGoogleDriveService()
    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    logger = logging.getLogger()

    # get_folder_name
    get_folder_name_mock = mocker.patch(
        ActionScenarioTestPath.GET_FOLDER_NAME.value,
        return_value=ActionResult(
            next_action=FolderActionId.ACTION_FOLDER.value, folder=folder
        ),
    )

    # action folder
    console_adapter.select.side_effect = [exception, ScenarioId.EXIT.value]

    scenario = ActionFolderScenario(
        service=service,
        console_adapter=console_adapter,
        logger=logger,
    )

    exit_result = ActionResult(
        next_action=ScenarioId.EXIT.value,
        folder=None,
    )

    action = scenario.run()

    assert action == exit_result
    assert console_adapter.select.call_count >= 1

    get_folder_name_mock.assert_called_once_with(
        service=service,
        console_adapter=console_adapter,
    )
    console_adapter.console_print.assert_any_call(
        message=expected_result.message, color=expected_result.color
    )
