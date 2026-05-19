import pandas as pd
from pathlib import Path
from openpyxl import Workbook, load_workbook

from modules.config import DATA_DIR, COLUMNS
from modules.utils import current_sheet_name

class ExcelManager:

    def __init__(self, file_name):
        self.file_path = DATA_DIR / file_name
        self.sheet_name = current_sheet_name()

        self._initialize_workbook()

    def _initialize_workbook(self):

        if not self.file_path.exists():

            wb = Workbook()

            default_sheet = wb.active
            wb.remove(default_sheet)

            ws = wb.create_sheet(self.sheet_name)

            ws.append(COLUMNS)

            wb.save(self.file_path)

        else:
            wb = load_workbook(self.file_path)

            if self.sheet_name not in wb.sheetnames:

                ws = wb.create_sheet(self.sheet_name)

                ws.append(COLUMNS)

                wb.save(self.file_path)

    def load_data(self):

        try:
            df = pd.read_excel(
                self.file_path,
                sheet_name=self.sheet_name
            )

            return df

        except Exception:
            return pd.DataFrame(columns=COLUMNS)

    def save_data(self, df):

        with pd.ExcelWriter(
            self.file_path,
            engine="openpyxl",
            mode="a",
            if_sheet_exists="replace"
        ) as writer:

            df.to_excel(
                writer,
                sheet_name=self.sheet_name,
                index=False
            )