import os
import shutil
from datetime import datetime

source_path = input("Enter source folder path: ")
backup_path = input("Enter backup folder path: ")
for file in os.listdir(source_path):
    if os.path.isfile(os.path.join(source_path, file)):
        if os.path.exists(os.path.join(backup_path, file)):
            if os.path.getmtime(os.path.join(source_path, file)) > os.path.getmtime(
                os.path.join(backup_path, file)
            ):
                shutil.copy2(os.path.join(source_path, file), backup_path)
                print(f"{file} updated in backup !")
        else:
            shutil.copy2(os.path.join(source_path, file), backup_path)
            print("Things Backedup !!")
