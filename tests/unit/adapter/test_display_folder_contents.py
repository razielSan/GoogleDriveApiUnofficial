from typing import List
import pytest
from rich.console import Console
import logging

from google_drive.presentation.user.adapter import BeaupyConsoleAdapter
from google_drive.dto.google_drive import FolderContentPage, FolderContent
from google_drive.presentation.user.settings import adapter_settings
from google_drive.application.api.settings import api_settings


@pytest.mark.unit
@pytest.mark.parametrize(
    "contents",
    [
        [
            FolderContent(
                id="1",
                name="first ",
                mimeType="first/jpg",
                size="10",
            )
        ],
        [
            FolderContent(
                id="1",
                name="first ",
                mimeType="first/jpg",
                size="10",
            ),
            FolderContent(
                id="2",
                name="second",
                mimeType="second/jpg",
                size="20",
            ),
            FolderContent(
                id="3",
                name="third",
                mimeType="third/jpg",
                size="30",
            ),
        ],
    ],
)
def test_display_folder_contents(
    logger: logging.Logger,
    contents: List[FolderContent],
) -> None:
    title = "Test Display Folder Content"
    console = Console(record=True)
    folders = FolderContentPage(
        files=contents,
        next_page_token=None,
    )

    adapter = BeaupyConsoleAdapter(
        console=console,
        logger=logger,
        settings=adapter_settings,
    )

    adapter.display_folder_contents(folders=folders, title=title)

    output = console.export_text()
    for content in folders.files:
        assert content.name in output
        assert content.size in output
        assert content.mime_type in output
        assert content.id in output

    assert title in output


@pytest.mark.unit
def test_display_folder_contents_limit(logger: logging.Logger) -> None:
    title = "Test Display Folder Content"
    console = Console(record=True)
    first_content = FolderContent(
        id="1",
        name="first ",
        mimeType="first/jpg",
        size="10",
    )
    seoncd_content = FolderContent(
        id="2",
        name="second",
        mimeType="second/jpg",
        size="20",
    )
    third_content = FolderContent(
        id="3",
        name="third",
        mimeType="third/jpg",
        size="30",
    )
    contents = FolderContentPage(
        files=[first_content, seoncd_content, third_content], next_page_token=None
    )

    adapter = BeaupyConsoleAdapter(
        console=console,
        logger=logger,
        settings=adapter_settings,
    )

    adapter.display_folder_contents(folders=contents, title=title, limit=2)

    output = console.export_text()

    for content in [seoncd_content, first_content]:
        assert content.id in output
        assert content.name in output
        assert content.mime_type in output
        assert content.size in output

    assert third_content.id not in output
    assert third_content.name not in output
    assert third_content.mime_type not in output
    assert third_content.size not in output


@pytest.mark.unit
def test_display_folder_contents_empty_folder(
    logger: logging.Logger,
) -> None:
    title = "Test Display Folder Content"
    console = Console(record=True)
    contents = FolderContentPage(
        files=[],
        next_page_token=None,
    )

    adapter = BeaupyConsoleAdapter(
        console=console,
        logger=logger,
        settings=adapter_settings,
    )

    empty_value = "+++++"
    adapter.display_folder_contents(
        folders=contents, title=title, empty_value=empty_value
    )

    output = console.export_text()

    assert title in output
    assert output.count(empty_value) >= 4


@pytest.mark.unit
@pytest.mark.parametrize(
    "content",
    [
        FolderContent(
            id="1",
            name="first ",
            mimeType="image/jpg",
            size=None,
        ),
        FolderContent(
            id="1",
            name="first ",
            mimeType=api_settings.mime_type_folder,
            size=None,
        ),
    ],
)
def test_display_folder_contents_not_size(
    logger: logging.Logger,
    content: FolderContent,
) -> None:
    title = "Test Display Folder Content"
    console = Console(record=True)
    folders = FolderContentPage(
        files=[content],
        next_page_token=None,
    )

    adapter = BeaupyConsoleAdapter(
        console=console,
        logger=logger,
        settings=adapter_settings,
    )

    empty_value = "+++++"
    adapter.display_folder_contents(
        folders=folders, title=title, empty_value=empty_value
    )

    output = console.export_text()
    assert empty_value in output
    assert content.id in output
    assert content.name in output
    assert output.count(empty_value) == 1
    assert title in output


@pytest.mark.unit
def test_convert_mime_type_in_folder(
    logger: logging.Logger,
) -> None:
    title = "Test Display Folder Content"
    console = Console(record=True)
    content = FolderContent(
        id="1",
        name="first ",
        mimeType=api_settings.mime_type_folder,
        size="103434343",
    )
    folders = FolderContentPage(
        files=[content],
        next_page_token=None,
    )

    adapter = BeaupyConsoleAdapter(
        console=console,
        logger=logger,
        settings=adapter_settings,
    )
    adapter.display_folder_contents(folders=folders, title=title)

    output = console.export_text()
    assert content.size in output
    assert content.id in output
    assert content.name in output
    assert "folder" in output
