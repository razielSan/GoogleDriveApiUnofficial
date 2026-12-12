import pytest
from rich.console import Console
import logging

from google_drive.presentation.user.adapter import BeaupyConsoleAdapter
from google_drive.presentation.user.settings import adapter_settings


@pytest.mark.unit
def test_display_controls_success() -> None:
    logger = logging.getLogger()

    console = Console(record=True)
    border_style = "#FFFFFF"
    adapter = BeaupyConsoleAdapter(
        console=console, logger=logger, settings=adapter_settings
    )
    adapter.display_controls(border_style=border_style)

    output = console.export_text()

    assert adapter_settings.exit_title in output
    assert adapter_settings.exit_console in output
    assert adapter_settings.exit_button in output
