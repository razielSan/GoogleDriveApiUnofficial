import pytest

from google_drive.dto.google_drive import DriveObjectMetadata, AccessLevelObject
from google_drive.presentation.utils.show import show_metadata_object
from google_drive.application.api.settings import api_settings

@pytest.mark.unit
def test_show_metadat_object() -> None:
    access_levels = AccessLevelObject(
        canDelete=True,
        canDownload=True,
        canEdit=True
    )
    metadata = DriveObjectMetadata(
        id="1",
        name="test",
        mimeType="image/jpeg",
        size="543210",
        parents=["1234567"],
        createdTime='createdTime',
        modifiedTime="modifiedTime",
        webViewLink="link",
        description="description",
        trashed=True,
        shared=True,
        md5Checksum="checksum",
        capabilities=access_levels
    )
    info_object = show_metadata_object(metadata=metadata)
    assert metadata.id in info_object
    assert metadata.name in info_object
    assert metadata.mime_type in info_object
    assert metadata.size + ' bytes' in info_object
    assert str(metadata.parents) in info_object
    assert metadata.created_time in info_object
    assert metadata.modified_time in info_object
    assert metadata.web_view_link in info_object
    assert metadata.description in info_object
    assert info_object.count("True") == 5


@pytest.mark.unit
def test_none_values() -> None:
    metadata = DriveObjectMetadata(
        id="1",
        name="test",
        mimeType=api_settings.mime_type_folder,
        size=None,
        parents=None,
        createdTime=None,
        modifiedTime=None,
        webViewLink=None,
        description=None,
        trashed=None,
        shared=None,
        md5Checksum=None,
        capabilities=None
    )
    empty_value = "+++"
    info_object = show_metadata_object(metadata=metadata, empty_value=empty_value)
    assert metadata.id in info_object
    assert metadata.name in info_object
    assert info_object.count(empty_value) == 9


@pytest.mark.unit
def test_type_folder_and_none_access_levels() -> None:
    access_levels = AccessLevelObject(
        canDelete=None,
        canDownload=None,
        canEdit=None
    )
    empty_value ="+++"
    metadata = DriveObjectMetadata(
        id="1",
        name="test",
        mimeType=api_settings.mime_type_folder,
        size="543210",
        parents=["1234567"],
        createdTime='createdTime',
        modifiedTime="modifiedTime",
        webViewLink="link",
        description="description",
        trashed=False,
        shared=False,
        md5Checksum="checksum",
        capabilities=access_levels
    )
    info_object = show_metadata_object(metadata=metadata, empty_value=empty_value)

    assert "folder" in info_object
    assert info_object.count(empty_value) == 3
    assert info_object.count("False") == 2