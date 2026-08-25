from google import genai
from dotenv import load_dotenv

from tools import (
    get_client_balance,
    get_unpaid_invoices,
    create_followup_task,
    get_tasks
)

from rag import retrieve_company_context


# Load environment variables from .env
load_dotenv()

# Create Gemini client
client = genai.Client()

conversation_history = []

# Tools available to the AI agent
TOOLS = [
    get_client_balance,
    get_unpaid_invoices,
    create_followup_task,
    get_tasks
]


def ask_agent(user_message: str):

    conversation_history.append(
        {
            "role": "user",
            "message": user_message
        }
    )

    company_context = retrieve_company_context(user_message)

    history_text = ""

    for item in conversation_history[-6:]:
        history_text += (
            f"{item['role']}: {item['message']}\n"
        )

    prompt = f"""
Conversation history:
{history_text}

Current user request:
{user_message}

Relevant company context:
{company_context}

Use management-system tools for live client,
invoice, balance, or task data.

Use company context for policies and procedures.

Never invent financial or client information.

Use previous conversation context when the
current request depends on earlier messages.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "tools": TOOLS,
            "system_instruction": """
            You are an AI assistant for a client management system.

            Use tools for live business data.
            Use provided context for policies and procedures.
            Use conversation history to understand follow-up questions.

            Never invent financial or client information.
            Do not create follow-up tasks unless explicitly requested.

            Keep responses short and clear.
            """
        }
    )

    answer = response.text

    conversation_history.append(
        {
            "role": "assistant",
            "message": answer
        }
    )

    return answer

