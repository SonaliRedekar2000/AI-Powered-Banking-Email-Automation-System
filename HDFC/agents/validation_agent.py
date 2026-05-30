import requests


def validation_agent(state):

    entities = state["entities"]

    account_number = entities.get("account_number")

    response = requests.get(
        f"http://127.0.0.1:8000/balance/{account_number}"
    )

    if response.status_code == 200:

        state["validations"] = {
            "account_valid": True
        }

    else:

        state["validations"] = {
            "account_valid": False
        }

    return state