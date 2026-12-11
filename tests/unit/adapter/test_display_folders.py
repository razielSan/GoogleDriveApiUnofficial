from unittest.mock import Mock

import pytest
from rich.console import Console
import logging
from pytest_mock import MockFixture

from google_drive.presentation.user.adapter import BeaupyConsoleAdapter
from google_drive.test_data.paths import AdapterTestPath
from google_drive.dto.google_drive import Folder


@pytest.mark.unit
def test_display_folders_success(mocker: MockFixture) -> None:
    title = "Test"
    console = Mock(spec=Console)
    logger = logging.getLogger()
    folder = Folder(id="1", name="test", parents=["0"], parent_name="my disk")

    table = mocker.patch(AdapterTestPath.TABLE.value)
    adapter = BeaupyConsoleAdapter(console=console, logger=logger)
    adapter.display_folders(folders=[folder], title=title)
    table.assert_any_call(title=title)
    console.print.assert_called()
    table.return_value.add_row.assert_called_once_with(
        folder.name,
        folder.parent_name,
        folder.id,
        "[link=https://drive.google.com/drive/folders/1]Open[/link]",
    )
