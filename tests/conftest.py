import logging

from rich.console import Console
import pytest

from google_drive.presentation.user.adapter import BeaupyConsoleAdapter
from google_drive.application.domain.protocol import ConsoleAdapterProtocol


@pytest.fixture(scope="session")
def adapter() -> ConsoleAdapterProtocol:
    logger = logging.getLogger(name=__name__)
    console = Console()
    beapy_adapter = BeaupyConsoleAdapter(console=console, logger=logger)
    return beapy_adapter
