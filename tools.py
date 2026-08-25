from data import clients, invoices, tasks
from logs import log_action


def get_client_balance(client_name: str):
    """Get the outstanding balance of a client."""

    client = clients.get(client_name)

    if not client:
        return {
            "success": False,
            "error": "Client not found"
        }

    return {
        "success": True,
        "client": client_name,
        "balance": client["balance"]
    }


def get_unpaid_invoices(client_name: str):
    """Get unpaid invoices for a client."""

    unpaid = [
        invoice
        for invoice in invoices
        if invoice["client"] == client_name
        and invoice["status"] == "unpaid"
    ]

    return {
        "success": True,
        "client": client_name,
        "invoices": unpaid
    }


def create_followup_task(invoice_id: int):
    """Create a follow-up task for an invoice."""

    invoice = next(
        (
            item
            for item in invoices
            if item["invoice_id"] == invoice_id
        ),
        None
    )

    if not invoice:
        return {
            "success": False,
            "error": "Invoice not found"
        }

    task = {
        "invoice_id": invoice_id,
        "client": invoice["client"],
        "title": f"Follow up invoice #{invoice_id}",
        "status": "pending"
    }

    tasks.append(task)

    log_action(
        "create_followup_task",
        {
            "invoice_id": invoice_id,
            "client": invoice["client"]
        }
    )

    return {
        "success": True,
        "task": task
    }


def send_payment_reminder(invoice_id: int):
    """Send a payment reminder for an unpaid invoice."""

    invoice = next(
        (
            item
            for item in invoices
            if item["invoice_id"] == invoice_id
        ),
        None
    )

    if not invoice:
        return {
            "success": False,
            "error": "Invoice not found"
        }

    log_action(
        "send_payment_reminder",
        {
            "invoice_id": invoice_id,
            "client": invoice["client"]
        }
    )

    return {
        "success": True,
        "message": f"Payment reminder sent to {invoice['client']}"
    }


def get_tasks():
    """Get all follow-up tasks."""

    return {
        "success": True,
        "tasks": tasks
    }