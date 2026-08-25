from agent import ask_agent
from tools import send_payment_reminder


pending_action = None


print("AI Management Assistant")
print("Type 'exit' to quit.\n")


while True:
    user_message = input("Admin: ")

    if user_message.lower() == "exit":
        print("Assistant closed.")
        break

    # Handle confirmation
    if pending_action:

        if user_message.lower() == "yes":

            if pending_action["tool"] == "send_payment_reminder":

                result = send_payment_reminder(
                    pending_action["invoice_id"]
                )

                print("\nAI:", result["message"])
                print()

            pending_action = None
            continue

        elif user_message.lower() == "no":

            print("\nAI: Action cancelled.\n")

            pending_action = None
            continue

        else:
            print("\nAI: Please type YES or NO.\n")
            continue


    # Simple sensitive-action detection for our prototype
    if "send" in user_message.lower() and \
       "reminder" in user_message.lower():

        invoice_id = input(
            "Invoice ID to send reminder for: "
        )

        try:
            invoice_id = int(invoice_id)

            pending_action = {
                "tool": "send_payment_reminder",
                "invoice_id": invoice_id
            }

            print(
                f"\nAI: Send payment reminder for "
                f"invoice #{invoice_id}?"
            )

            print("Type YES to confirm or NO to cancel.\n")

        except ValueError:
            print("\nAI: Invalid invoice ID.\n")

        continue


    try:
        response = ask_agent(user_message)

        print("\nAI:", response)
        print()

    except Exception as error:
        print("\nAI: Something went wrong.")
        print("Error:", error)
        print()