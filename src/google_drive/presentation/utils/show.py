from google_drive.dto.google_drive import FolderContentPage
from google_drive.application.api.settings import api_settings
from google_drive.dto.google_drive import DriveObjectMetadata


def format_optional_value(value: object, empty_value: str = "-") -> str:
    return str(value) if value is not None else empty_value


def show_information_about_the_amount_of_content(folders: FolderContentPage) -> str:
    info = (
        "The total amount of content on the page: "
        "{total}\nFolders: {folder}\nFiles: {file}\nNext page: {page}"
    )
    total = len(folders.files)
    count_folders = 0
    count_files = 0
    for content in folders.files:
        if content.mime_type == api_settings.mime_type_folder:
            count_folders += 1
        else:
            count_files += 1
    page = "yes" if folders.next_page_token else "no"
    return info.format(
        total=total,
        folder=count_folders,
        file=count_files,
        page=page,
    )


def show_metadata_object(
    metadata: DriveObjectMetadata,
    empty_value: str = "-",
) -> str:
    access_levels = metadata.capabilities
    type_object = (
        "folder"
        if metadata.mime_type == api_settings.mime_type_folder
        else metadata.mime_type
    )

    size = f"{metadata.size} bytes" if metadata.size is not None else empty_value
    info = (
        f"The data obtained\n\n"
        f"Id: {metadata.id}\n"
        f"Name: {metadata.name}\n"
        f"Type: {type_object}\n"
        f"Size: {size}\n"
        f"Parents id: {format_optional_value(value=metadata.parents, empty_value=empty_value)}\n"
        f"Created time: {format_optional_value(value=metadata.created_time, empty_value=empty_value)}\n"
        f"Modified time: {format_optional_value(value=metadata.modified_time, empty_value=empty_value)}\n"
        f"View link: {format_optional_value(value=metadata.web_view_link, empty_value=empty_value)}\n"
        f"Description: {format_optional_value(value=metadata.description, empty_value=empty_value)}\n"
        f"Trashed: {format_optional_value(value=metadata.trashed, empty_value=empty_value)}\n"
        f"Shared: {format_optional_value(value=metadata.shared, empty_value=empty_value)}\n"
        f"File checksum: {format_optional_value(value=metadata.md5_checksum, empty_value=empty_value)}\n\n"
    )

    info_access_levels = ""
    if access_levels:
        info_access_levels = (
            "Access rights\n\n"
            f"Edit: {format_optional_value(value=access_levels.can_edit, empty_value=empty_value)}\n"
            f"Delete: {format_optional_value(value=access_levels.can_delete, empty_value=empty_value)}\n"
            f"Download: {format_optional_value(value=access_levels.can_download, empty_value=empty_value)}\n"
        )
    return info + info_access_levels
