import streamlit as st
from datetime import date

from modules.config import (
    PAYMENT_MODES,
    TRANSACTION_TYPES
)

from modules.utils import current_year_file
from modules.excel_manager import ExcelManager
from modules.transaction_service import TransactionService

st.set_page_config(
    page_title="Ledger Automation",
    layout="wide"
)

manager = ExcelManager(current_year_file())
service = TransactionService(manager)

st.title("Ledger Automation")

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Add Transaction",
        "View Transactions"
    ]
)

# ------------------------
# ADD TRANSACTION
# ------------------------

if menu == "Add Transaction":

    st.subheader("Add Transaction")

    with st.form("txn_form"):

        txn_date = st.date_input(
            "Date",
            value=date.today()
        )

        biller = st.text_input("Biller")

        amount = st.number_input(
            "Amount",
            min_value=0.0,
            step=1.0
        )

        mode = st.selectbox(
            "Mode",
            PAYMENT_MODES
        )

        txn_type = st.selectbox(
            "Type",
            TRANSACTION_TYPES
        )

        notes = st.text_area("Notes")

        submitted = st.form_submit_button(
            "Save Transaction"
        )

        if submitted:

            service.add_transaction(
                str(txn_date),
                biller,
                amount,
                mode,
                txn_type,
                notes
            )

            st.success("Transaction Added Successfully")

# ------------------------
# VIEW TRANSACTIONS
# ------------------------

elif menu == "View Transactions":

    st.subheader("Transactions")

    col1, col2, col3 = st.columns(3)

    with col1:
        biller_filter = st.text_input(
            "Filter Biller"
        )

    with col2:
        type_filter = st.selectbox(
            "Filter Type",
            [""] + TRANSACTION_TYPES
        )

    with col3:
        mode_filter = st.selectbox(
            "Filter Mode",
            [""] + PAYMENT_MODES
        )

    df = service.filter_transactions(
        biller_filter,
        type_filter,
        mode_filter
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    st.subheader("Delete Transaction")

    txn_id = st.number_input(
        "Transaction ID",
        min_value=1,
        step=1
    )

    if st.button("Delete"):

        service.delete_transaction(txn_id)

        st.success("Transaction Deleted")