import logging
from unittest.mock import Mock

import pytest
from pytest_mock import MockerFixture

from google_drive.dto.google_drive import ActionResult, Folder
from google_drive.presentation.scenario import ActionFolderScenario
from google_drive.presentation.event import FolderActionId
from google_drive.presentation.settings import ScenarioId
from google_drive.presentation.protocol import ConsoleAdapterProtocol
from google_drive.presentation.settings import (
    action_folder_scenario,
    create_folder_scenario,
)
from tests.test_data.paths import ActionScenarioTestPath
from tests.test_data.service import FakeGoogleDriveService
from tests.test_data.utils import get_display_folders


@pytest.mark.integration
def test_action_scenario_dispatches_action_folder(
    mocker: MockerFixture,
)-> None:
    folder = Folder(id="1", name="Test", parents=["0"], parent_name="My disk")
    service = FakeGoogleDriveService(folders=[folder])
    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    logger = logging.getLogger()

    initial_result = ActionResult(
        next_action=FolderActionId.ACTION_FOLDER.value, folder=folder
    )
    exit_result = ActionResult(
        next_action=ScenarioId.EXIT.value,
        folder=None,
    )

    # get_folder_name
    get_folder_name_mock = mocker.patch(
        ActionScenarioTestPath.GET_FOLDER_NAME.value, return_value=initial_result
    )

    # action folder
    console_adapter.select.return_value = ScenarioId.EXIT.value

    scenario = ActionFolderScenario(
        service=service, console_adapter=console_adapter, logger=logger
    )
    action_scenario = scenario.run()

    assert action_scenario == exit_result

    assert console_adapter.select.call_count == 1
    console_adapter.select.assert_any_call(
        choices=action_folder_scenario.CHOICES,
        pointer=action_folder_scenario.POINTER,
    )
    get_folder_name_mock.assert_called_once_with(
        service=service,
        console_adapter=console_adapter,
    )


@pytest.mark.integration
def test_switch_between_action_folder_and_create_folder(
    mocker: MockerFixture,
) -> None:
    folder = Folder(id="1", name="Test", parents=["0"], parent_name="My disk")
    create_folder_name = "Data"
    service = FakeGoogleDriveService(folders=[folder])
    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    logger = logging.getLogger()

    initial_result = ActionResult(
        next_action=FolderActionId.ACTION_FOLDER.value, folder=folder
    )
    exit_result = ActionResult(
        next_action=ScenarioId.EXIT.value,
        folder=None,
    )

    # get_folder_name
    get_folder_name_mock = mocker.patch(
        ActionScenarioTestPath.GET_FOLDER_NAME.value, return_value=initial_result
    )

    console_adapter.select.side_effect = [
        FolderActionId.CREATE_FOLDER.value,  # action folder
        ScenarioId.EXIT.value,  # create_folder
    ]

    # create_folder
    console_adapter.enter_text.return_value = create_folder_name
    console_adapter.confirm_action.return_value = False

    scenario = ActionFolderScenario(
        service=service, console_adapter=console_adapter, logger=logger
    )

    action_scenario = scenario.run()

    assert action_scenario == exit_result

    assert (
        service.processing_get_full_information_folders(name=create_folder_name) == []
    )
    assert console_adapter.select.call_count == 2
    assert console_adapter.enter_text.call_count == 1
    assert console_adapter.confirm_action.call_count == 1
    console_adapter.select.assert_any_call(
        choices=action_folder_scenario.CHOICES,
        pointer=action_folder_scenario.POINTER,
    )
    console_adapter.enter_text.assert_any_call(
        message=create_folder_scenario.MESSAGE,
        color=create_folder_scenario.COLOR,
    )
    get_folder_name_mock.assert_called_once_with(
        service=service,
        console_adapter=console_adapter,
    )


@pytest.mark.integration
def test_create_folder_and_navigate_to_it(
    mocker: MockerFixture,
) -> None:
    folder = Folder(
        id="1",
        name="Test",
        parents=["0"],
        parent_name="My disk",
    )
    created_folder = Folder(
        name="Data",
        parents=[folder.id],
        parent_name=folder.name,
        id="2",
    )
    service = FakeGoogleDriveService(folders=[folder])
    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    logger = logging.getLogger()

    initial_result = ActionResult(
        next_action=FolderActionId.ACTION_FOLDER.value, folder=folder
    )
    exit_result = ActionResult(
        next_action=ScenarioId.EXIT.value,
        folder=None,
    )

    # get_folder_name
    get_folder_name_mock = mocker.patch(
        ActionScenarioTestPath.GET_FOLDER_NAME.value, return_value=initial_result
    )

    console_adapter.select.side_effect = [
        FolderActionId.CREATE_FOLDER.value,  # action folder
        ScenarioId.EXIT.value,  # create_folder
    ]

    # create_folder
    console_adapter.enter_text.return_value = created_folder.name
    console_adapter.confirm_action.side_effect = [True, True]

    scenario = ActionFolderScenario(
        service=service, console_adapter=console_adapter, logger=logger
    )

    action_scenario = scenario.run()

    assert action_scenario == exit_result

    assert (
        service.processing_get_full_information_folders(name=created_folder.name)[0]
        == created_folder
    )
    assert console_adapter.select.call_count == 2
    assert console_adapter.enter_text.call_count == 1
    assert console_adapter.confirm_action.call_count == 2
    display_calls = get_display_folders(
        console_adapter=console_adapter,
        name_argument="folders",
    )

    assert display_calls[0] == [folder]
    assert display_calls[-1] == [created_folder]

    console_adapter.select.assert_any_call(
        choices=action_folder_scenario.CHOICES,
        pointer=action_folder_scenario.POINTER,
    )
    console_adapter.enter_text.assert_any_call(
        message=create_folder_scenario.MESSAGE,
        color=create_folder_scenario.COLOR,
    )
    get_folder_name_mock.assert_called_once_with(
        service=service,
        console_adapter=console_adapter,
    )


@pytest.mark.integration
def test_return_from_create_folder_to_the_current_folder(
    mocker: MockerFixture,
) -> None:
    folder = Folder(id="1", name="Test", parents=["0"], parent_name="My disk")
    created_folder = Folder(
        name="Data",
        parents=[folder.id],
        parent_name=folder.name,
        id="2",
    )
    service = FakeGoogleDriveService(folders=[folder])
    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    logger = logging.getLogger()

    initial_result = ActionResult(
        next_action=FolderActionId.ACTION_FOLDER.value, folder=folder
    )
    exit_result = ActionResult(
        next_action=ScenarioId.EXIT.value,
        folder=None,
    )

    # get_folder_name
    get_folder_name_mock = mocker.patch(
        ActionScenarioTestPath.GET_FOLDER_NAME.value, return_value=initial_result
    )

    console_adapter.select.side_effect = [
        FolderActionId.CREATE_FOLDER.value,  # action folder
        ScenarioId.EXIT.value,  # create_folder
    ]

    # create_folder
    console_adapter.enter_text.return_value = created_folder.name
    console_adapter.confirm_action.side_effect = [True, False]

    scenario = ActionFolderScenario(
        service=service, console_adapter=console_adapter, logger=logger
    )

    action_scenario = scenario.run()

    assert action_scenario == exit_result

    assert (
        service.processing_get_full_information_folders(name=created_folder.name)[0]
        == created_folder
    )
    assert console_adapter.select.call_count == 2
    assert console_adapter.enter_text.call_count == 1
    assert console_adapter.confirm_action.call_count == 2
    display_calls = get_display_folders(
        console_adapter=console_adapter,
        name_argument="folders",
    )

    assert display_calls[0] == [folder]
    assert display_calls[-1] == [folder]

    console_adapter.select.assert_any_call(
        choices=action_folder_scenario.CHOICES,
        pointer=action_folder_scenario.POINTER,
    )
    console_adapter.enter_text.assert_any_call(
        message=create_folder_scenario.MESSAGE,
        color=create_folder_scenario.COLOR,
    )
    get_folder_name_mock.assert_called_once_with(
        service=service,
        console_adapter=console_adapter,
    )


@pytest.mark.integration
def test_exit_from_scenario_at_once(
    mocker: MockerFixture,
) -> None:
    service = FakeGoogleDriveService()
    console_adapter = Mock(spec=ConsoleAdapterProtocol)
    logger = logging.getLogger()

    # get_folder_name
    get_folder_name_mock = mocker.patch(
        ActionScenarioTestPath.GET_FOLDER_NAME.value,
        side_effect=KeyboardInterrupt("Exit"),
    )

    scenario = ActionFolderScenario(
        service=service, console_adapter=console_adapter, logger=logger
    )

    with pytest.raises(KeyboardInterrupt):
        scenario.run()

    get_folder_name_mock.assert_called_once_with(
        service=service,
        console_adapter=console_adapter,
    )
