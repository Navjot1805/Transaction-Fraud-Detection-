
import pandas as pd

from app.schemas import TransactionInput


FEATURE_COLUMNS = [
    "step",
    "type",
    "amount",
    "oldbalanceOrg",
    "oldbalanceDest",
    "hour_of_day",
    "time_period",
    "hour_sin",
    "hour_cos"
]


def prepare_transaction(transaction: TransactionInput):

    transaction_dict = transaction.model_dump()

    transaction_data = pd.DataFrame(
        [transaction_dict],
        columns=FEATURE_COLUMNS
    )

    return transaction_data
