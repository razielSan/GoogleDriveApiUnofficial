import pytest
from rich.console import Console
import logging

from google_drive.presentation.user.adapter import BeaupyConsoleAdapter
from google_drive.dto.google_drive import Folder
from google_drive.presentation.user.settings import adapter_settings


@pytest.mark.unit
def test_display_folders_contract() -> None:
    title = "Test"
    console = Console(record=True)
    logger = logging.getLogger()
    folder = Folder(id="1", name="test", parents=["0"], parent_name="my disk")

    adapter = BeaupyConsoleAdapter(
        console=console,
        logger=logger,
        settings=adapter_settings,
    )

    adapter.display_folders(folders=[folder], title=title)

    output = console.export_text()
    
    assert folder.name in output
    assert folder.parent_name in output
    assert folder.id in output
    assert title in output

