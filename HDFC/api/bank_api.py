from fastapi import FastAPI

from config.insert_data import (
    get_account_balance,
    get_card_transactions
)

app = FastAPI()


@app.get("/")
def home():

    return {
        "message": "Bank API Running Successfully"
    }


@app.get("/balance/{account_number}")
def balance(account_number: str):

    return get_account_balance(account_number)


@app.get("/transactions/{card_number}")
def transactions(card_number: str):

    return get_card_transactions(card_number)