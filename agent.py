from google import genai
from dotenv import load_dotenv

from tools import (
    get_client_balance,
    get_unpaid_invoices,
    create_followup_task
)

from rag import retrieve_company_context


# Load environment variables from .env
load_dotenv()

# Create Gemini client
client = genai.Client()


# Tools available to the AI agent
TOOLS = [
    get_client_balance,
    get_unpaid_invoices,
    create_followup_task
]


def ask_agent(user_message: str):

    # Retrieve company knowledge for possible policy/document questions
    company_context = retrieve_company_context(user_message)

    prompt = f"""
    User request:
    {user_message}

    Relevant company context:
    {company_context}

    Use management-system tools for live client, invoice,
    balance, or task data.

    Use the company context for company policies,
    procedures, and internal knowledge.

    Never invent financial or client information.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "tools": TOOLS,
            "system_instruction": """
            You are an AI assistant for a client management system.

            Use tools for live business data.

            Use provided company context for policy and
            knowledge questions.

            Never invent client, invoice, payment, or
            financial information.

            Do not create follow-up tasks unless the user
            explicitly asks you to create one.

            Keep answers short and clear.
            """
        }
    )

    return response.text


