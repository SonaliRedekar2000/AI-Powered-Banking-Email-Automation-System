from typing import TypedDict


class AgentState(TypedDict):
    email: str
    intents: list
    entities: dict
    validations: dict
    api_results: dict
    final_response: str