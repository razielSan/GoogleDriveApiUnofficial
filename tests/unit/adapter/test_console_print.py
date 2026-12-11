from unittest.mock import Mock

import pytest
from rich.console import Console
import logging

from google_drive.presentation.user.adapter import BeaupyConsoleAdapter


@pytest.mark.unit
def test_console_print_success() ->None:
    message = "Hello World"
    color = "blue"
    logger = logging.getLogger()
    console = Mock(spec=Console)
    adapter = BeaupyConsoleAdapter(
        console=console,
        logger=logger,
    )
    adapter.console_print(message=message, color=color)
    console.print.assert_called_once_with(
        message,
        style=color
    )