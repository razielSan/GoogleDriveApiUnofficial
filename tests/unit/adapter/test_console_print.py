import pytest
from rich.console import Console
import logging

from pytest_mock import MockFixture

from google_drive.presentation.user.adapter import BeaupyConsoleAdapter
from google_drive.presentation.user.settings import adapter_settings


@pytest.mark.unit
def test_console_print_success(mocker: MockFixture) ->None:
    message = "Hello World"
    color = "blue"
    logger = logging.getLogger()
    console = Console(record=True)
    adapter = BeaupyConsoleAdapter(
        console=console,
        logger=logger,
        settings=adapter_settings
    )

    console_print = mocker.spy(console, "print")

    adapter.console_print(message=message, color=color)

    output = console.export_text()

    assert message in output
    console_print.assert_called_once_with(message, style=color)