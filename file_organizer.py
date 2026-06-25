import os
import shutil

def organize_files(folder_path):
    if not os.path.exists(folder_path):
        return "Folder not found!"

    moved = 0

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isfile(file_path):
            ext = file.split('.')[-1].lower()

            if ext in ["jpg", "png", "jpeg"]:
                folder_name = "Images"
            elif ext == "pdf":
                folder_name = "PDFs"
            elif ext in ["txt", "docx", "pptx"]:
                folder_name = "Documents"
            else:
                folder_name = "Others"

            target_folder = os.path.join(folder_path, folder_name)
            os.makedirs(target_folder, exist_ok=True)

            try:
                shutil.move(file_path, os.path.join(target_folder, file))
                moved += 1
            except Exception as e:
                print("Error moving file:", file, e)

    return f"Files Organized Successfully! Moved: {moved}"