def email_agent(state):

    cleaned_email = state["email"].strip()

    return {
        **state,
        "email": cleaned_email
    }