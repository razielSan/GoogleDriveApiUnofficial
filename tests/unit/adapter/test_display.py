import pytest
from pytest_mock import MockFixture

from google_drive.application.domain.protocol import ConsoleAdapterProtocol
from google_drive.dto.google_drive import Folder


@pytest.mark.unit
def test_display_success(mocker: MockFixture, adapter: ConsoleAdapterProtocol) -> None:
    title = "Test"
    folder = Folder(id="1", name="Folder", parent_name="My disk", parents=["0"])
    message = "-----"
    color_message = "blue"

    display_folders = mocker.patch.object(adapter, "display_folders")
    display_controls = mocker.patch.object(adapter, "display_controls")
    console_print = mocker.patch.object(adapter, "console_print")

    adapter.display(
        title=title,
        folders=[folder],
        message_next_display=message,
        color_message=color_message,
    )
    display_folders.assert_called_once_with(folders=[folder], title=title)
    display_controls.assert_called_once_with( )
    console_print.assert_called_once_with(message=message, color=color_message)


