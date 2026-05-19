from datetime import datetime
import shutil
from modules.config import BACKUP_DIR

def current_year_file():
    year = datetime.now().year
    return f"{year}.xlsx"

def current_sheet_name():
    return datetime.now().strftime("%B")

def backup_file(file_path):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    backup_name = f"{timestamp}_{file_path.name}"

    shutil.copy(
        file_path,
        BACKUP_DIR / backup_name
    )