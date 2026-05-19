from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
BACKUP_DIR = BASE_DIR / "backup"

DATA_DIR.mkdir(exist_ok=True)
BACKUP_DIR.mkdir(exist_ok=True)

COLUMNS = [
    "ID",
    "Date",
    "Biller",
    "Amount",
    "Mode",
    "Type",
    "Notes"
]

PAYMENT_MODES = [
    "Cash",
    "UPI",
    "Cheque"
]

TRANSACTION_TYPES = [
    "Credit",
    "Debit"
]