import os
import shutil
from datetime import datetime

# Source folder to backup
source_folder = r"C:\Users\Acer\Documents\Wisecow"

# Backup folder (change to a valid path on your system)
backup_folder = r"C:\Backups\Wisecow"

# Create backup folder if it doesn't exist
os.makedirs(backup_folder, exist_ok=True)

# Create a timestamped backup folder
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
dest_folder = os.path.join(backup_folder, f"backup_{timestamp}")
shutil.copytree(source_folder, dest_folder)

print(f"Backup completed successfully to {dest_folder}")
