from agent import ask_agent


print("AI Management Assistant")
print("Type 'exit' to quit.\n")


while True:
    user_message = input("Admin: ")

    if user_message.lower() == "exit":
        print("Assistant closed.")
        break

    try:
        response = ask_agent(user_message)

        print("\nAI:", response)
        print()

    except Exception as error:
        print("\nAI: Something went wrong.")
        print("Error:", error)
        print()