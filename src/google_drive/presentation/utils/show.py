from google_drive.dto.google_drive import FolderContentPage
from google_drive.application.api.settings import api_settings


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
