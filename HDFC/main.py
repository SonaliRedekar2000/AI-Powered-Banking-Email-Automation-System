from workflows.graph_workflow import graph

from utils.email_reader import fetch_latest_email
from utils.email_sender import send_email


print("\nREADING EMAIL...\n")

email_data = fetch_latest_email()

customer_email = email_data["body"]

print(customer_email)

result = graph.invoke({
    "email": customer_email
})

final_response = result["final_response"]

print("\nSENDING EMAIL...\n")

send_email(
    to_email=email_data["from"],
    subject="Re: " + email_data["subject"],
    body=final_response
)

print("EMAIL SENT SUCCESSFULLY")