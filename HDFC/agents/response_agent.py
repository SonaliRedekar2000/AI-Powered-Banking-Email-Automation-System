from utils.llm import ask_llm


def response_agent(state):

    intents = state.get("intents", [])
    email = state.get("email", "")

    api_results = state.get("api_results", {})

    response = "Dear Customer,\n\n"

    # BALANCE
    if "BALANCE_ENQUIRY" in intents:

        balance_data = api_results.get("balance")

        if balance_data:

            response += (
                f"Account Balance:\n"
                f"Account XXXX7890 : "
                f"INR {balance_data['balance']}\n\n"
            )

    # TRANSACTIONS
    if "CARD_TRANSACTIONS" in intents:

        transactions = api_results.get("transactions", [])

        response += "Card Transactions:\n\n"

        for txn in transactions:

            response += (
                f"{txn['transaction_date']} | "
                f"{txn['merchant']} | "
                f"INR {txn['amount']}\n"
            )

        response += "\n"

    # GENERAL QUERY
    if "GENERAL_BANKING_QUERY" in intents:

        llm_response = ask_llm(
            f"""
            Answer this banking question professionally:

            {email}
            """
        )

        response += llm_response

    response += "\n\nThank You,\nSupport Team"

    state["final_response"] = response

    return state