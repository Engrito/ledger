from datetime import datetime
import pandas as pd

class TransactionService:

    def __init__(self, excel_manager):
        self.manager = excel_manager

    def get_transactions(self):
        return self.manager.load_data()

    def add_transaction(
        self,
        date,
        biller,
        amount,
        mode,
        txn_type,
        notes
    ):

        df = self.manager.load_data()

        next_id = 1

        if not df.empty:
            next_id = int(df["ID"].max()) + 1

        new_row = {
            "ID": next_id,
            "Date": date,
            "Biller": biller,
            "Amount": amount,
            "Mode": mode,
            "Type": txn_type,
            "Notes": notes
        }

        df = pd.concat(
            [df, pd.DataFrame([new_row])],
            ignore_index=True
        )

        self.manager.save_data(df)

    def delete_transaction(self, txn_id):

        df = self.manager.load_data()

        df = df[df["ID"] != txn_id]

        self.manager.save_data(df)

    def update_transaction(
        self,
        txn_id,
        updated_row
    ):

        df = self.manager.load_data()

        idx = df.index[df["ID"] == txn_id]

        if len(idx):

            index = idx[0]

            for key, value in updated_row.items():
                df.at[index, key] = value

            self.manager.save_data(df)

    def filter_transactions(
        self,
        biller=None,
        txn_type=None,
        mode=None
    ):

        df = self.manager.load_data()

        if biller:
            df = df[df["Biller"].str.contains(
                biller,
                case=False,
                na=False
            )]

        if txn_type:
            df = df[df["Type"] == txn_type]

        if mode:
            df = df[df["Mode"] == mode]

        return df