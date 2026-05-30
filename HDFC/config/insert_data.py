from config.db import cursor


def validate_account(account_number):

    query = """
    SELECT * FROM accounts
    WHERE account_number = %s
    """

    cursor.execute(query, (account_number,))

    return cursor.fetchone() is not None


def get_account_balance(account_number):

    query = """
    SELECT customer_name, balance
    FROM accounts
    WHERE account_number = %s
    """

    cursor.execute(query, (account_number,))

    return cursor.fetchone()


def get_card_transactions(card_number):

    query = """
    SELECT transaction_date, merchant, amount
    FROM card_transactions
    WHERE card_number = %s
    """

    cursor.execute(query, (card_number,))

    return cursor.fetchall()