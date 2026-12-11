from unittest.mock import Mock

import pytest
from rich.console import Console
from rich.panel import Panel
import logging

from google_drive.presentation.user.adapter import BeaupyConsoleAdapter


@pytest.mark.unit
def test_display_controls_success() -> None:
    logger = logging.getLogger()

    console = Mock(spec=Console)
    adapter = BeaupyConsoleAdapter(
        console=console,
        logger=logger,
    )
    adapter.display_controls()
    console.print.assert_called()

    panel = console.print.call_args.args[0]
    assert isinstance(panel, Panel)
    assert panel.title == "Controls"
    assert panel.border_style == "#FFFFFF"
