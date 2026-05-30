from utils.llm import llm
import json


def intent_agent(state):

    email = state["email"]

    prompt = f"""
    Identify banking intents from the email.

    Possible intents:
    - BALANCE_ENQUIRY
    - CARD_TRANSACTIONS
    - GENERAL_BANKING_QUERY

    Return ONLY JSON list.

    Email:
    {email}
    """

    response = llm.invoke(prompt)

    print("\nINTENT RAW RESPONSE:\n", response.content)

    cleaned = response.content.replace(
        "```json", ""
    ).replace(
        "```", ""
    ).strip()

    print("\nCLEANED INTENT RESPONSE:\n", cleaned)

    intents = json.loads(cleaned)

    # General query fallback
    if (
        "BALANCE_ENQUIRY" not in intents
        and "CARD_TRANSACTIONS" not in intents
    ):
        intents.append("GENERAL_BANKING_QUERY")

    state["intents"] = intents

    return state