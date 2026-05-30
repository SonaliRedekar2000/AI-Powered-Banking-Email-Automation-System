import requests


def api_agent(state):

    entities = state["entities"]

    account_numbers = entities.get("account_numbers", [])
    card_numbers = entities.get("card_numbers", [])

    api_results = {}

    # Balance API
    if account_numbers:

        account_number = account_numbers[0]

        response = requests.get(
            f"http://127.0.0.1:8000/balance/{account_number}"
        )

        api_results["balance"] = response.json()

    # Transactions API
    if card_numbers:

        card_number = card_numbers[0]

        response = requests.get(
            f"http://127.0.0.1:8000/transactions/{card_number}"
        )

        api_results["transactions"] = response.json()

    state["api_results"] = api_results

    return state