from utils.llm import llm
import json


def clean_json_response(text):

    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    return text


def entity_agent(state):

    email = state["email"]

    prompt = f"""
    You are a banking AI assistant.

    Extract:
    - account_numbers
    - card_numbers

    Return ONLY JSON.

    Email:
    {email}
    """

    response = llm.invoke(prompt)

    content = response.content

    print("\nENTITY RAW RESPONSE:\n", content)

    cleaned_content = clean_json_response(content)

    print("\nCLEANED ENTITY RESPONSE:\n", cleaned_content)

    try:
        entities = json.loads(cleaned_content)

    except Exception as e:
        print("Entity Parsing Error:", e)
        entities = {}

    return {
        **state,
        "entities": entities
    }