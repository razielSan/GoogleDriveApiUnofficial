import pytest

from google_drive.presentation.utils.show import (
    show_information_about_the_amount_of_content,
)
from google_drive.dto.google_drive import FolderContent, FolderContentPage
from google_drive.application.api.settings import api_settings


@pytest.mark.unit
@pytest.mark.parametrize(
    "folders, folder, file",
    [
        (
            FolderContentPage(
                files=[
                    FolderContent(
                        id="1", name="name", mimeType="image/jpg", size="1234"
                    ),
                    FolderContent(
                        id="2", name="name2", mimeType="image/jpg", size="1234"
                    ),
                    FolderContent(
                        id="3",
                        name="name3",
                        mimeType=api_settings.mime_type_folder,
                        size="1234",
                    ),
                ],
            ),
            1,
            2,
        ),
        (
            FolderContentPage(
                files=[
                    FolderContent(
                        id="3",
                        name="name3",
                        mimeType=api_settings.mime_type_folder,
                        size="1234",
                    ),
                ],
            ),
            1,
            0,
        ),
        (
            FolderContentPage(
                files=[
                    FolderContent(
                        id="3",
                        name="name3",
                        mimeType="image/jpg",
                        size="1234",
                    ),
                ],
            ),
            0,
            1,
        ),
    ],
)
def test_count_contents(
    folders: FolderContentPage, file: int, folder: int
):
    info = show_information_about_the_amount_of_content(folders=folders)
    assert str(folder) in info
    assert str(file) in info
    assert str(folder + file) in info
    if folder == 0 or file == 0:
        assert info.count(str(folder + file)) == 2


@pytest.mark.unit
def test_not_contents():
    info = show_information_about_the_amount_of_content(
        folders=FolderContentPage(
            files=[],
        ),
    )
    assert info.count("0") == 3
    assert "no" in info


@pytest.mark.unit
@pytest.mark.parametrize(
    "folders, next_page_token",
    [
        (
            FolderContentPage(
                files=[
                    FolderContent(
                        id="1", name="name", mimeType="image/jpg", size="1234"
                    ),
                ],
                next_page_token="12345",
            ),
            "yes",
        ),
        (
            FolderContentPage(
                files=[
                    FolderContent(
                        id="3",
                        name="name3",
                        mimeType=api_settings.mime_type_folder,
                        size="1234",
                    ),
                ],
            ),
            "no",
        ),
    ],
)
def test_presence_next_page_token(
    folders: FolderContentPage,
    next_page_token: str,
):
    info = show_information_about_the_amount_of_content(
        folders=folders
    )
    assert next_page_token in info
