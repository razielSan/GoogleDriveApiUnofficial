class GoogleDriveApiSettings:
    url = "https://www.googleapis.com/drive/v3/files"
    safe_url = "https://www.googleapis.com/drive/v3/files/{file_id}"
    files_path = "drive/v3/files"
    safe_files_path = "drive/v3/files/{file_id}"
    mime_type_folder = "application/vnd.google-apps.folder"


api_settings = GoogleDriveApiSettings()
