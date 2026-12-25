import logging

from rich.console import Console
import pytest
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from pytest_mock import MockerFixture

from google_drive.presentation.user.adapter import BeaupyConsoleAdapter
from google_drive.presentation.protocol import ConsoleAdapterProtocol
from google_drive.application.protocol import GoogleDriveApiProtocol
from google_drive.application.api.google_drive import GoogleDriveApi
from google_drive.presentation.user.settings import adapter_settings
from google_drive.application.api.settings import api_settings
from google_drive.infrastructure.google_drive import get_credentials
from tests.test_data.paths import NameFolderTest


@pytest.fixture(scope="session")
def adapter(
    logger: logging.Logger,
) -> ConsoleAdapterProtocol:
    console = Console()
    beapy_adapter = BeaupyConsoleAdapter(
        console=console,
        logger=logger,
        settings=adapter_settings,
    )
    return beapy_adapter


@pytest.fixture(scope="session")
def logger() -> logging.Logger:
    return logging.getLogger(name=__name__)


@pytest.fixture(scope="session")
def api_client(
    logger: logging.Logger,
) -> GoogleDriveApi:
    drive_resource = build(
        "drive",
        "v3",
        credentials=get_credentials(),
    )
    api_client = GoogleDriveApi(
        drive_resource=drive_resource, logger=logger, settings=api_settings
    )
    return api_client


@pytest.fixture
def mock_api_client(
    mocker: MockerFixture,
) -> GoogleDriveApiProtocol:
    return mocker.create_autospec(
        GoogleDriveApiProtocol,
        instance=True,
    )


@pytest.fixture
def test_folder(
    api_client: GoogleDriveApi,
):
    folders = api_client.get_full_information_folders(
        name=NameFolderTest.REAL_NAME_FOLDER.value,
    )
    folder = folders[0]
    created_folder = api_client.create_folder(
        name=NameFolderTest.TEST_NAME.value,
        parent_id=folder.id,
    )
    yield created_folder
    try:
        api_client.delete_folder(folder_id=created_folder.id)
    except HttpError as err:
        if err.resp.status != 404:
            raise
