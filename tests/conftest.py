import logging

from rich.console import Console
import pytest

from google_drive.presentation.user.adapter import BeaupyConsoleAdapter
from google_drive.presentation.protocol import ConsoleAdapterProtocol
from google_drive.presentation.user.settings import adapter_settings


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
