# Fake clients database

clients = {
    "Ahmad": {
        "balance": 75000,
        "email": "ahmad@example.com"
    },

    "Ali": {
        "balance": 25000,
        "email": "ali@example.com"
    },

    "Sara": {
        "balance": 0,
        "email": "sara@example.com"
    }
}


# Fake invoices database

invoices = [
    {
        "invoice_id": 105,
        "client": "Ahmad",
        "amount": 75000,
        "status": "unpaid",
        "days_overdue": 8
    },

    {
        "invoice_id": 106,
        "client": "Sara",
        "amount": 30000,
        "status": "paid",
        "days_overdue": 0
    },

    {
        "invoice_id": 107,
        "client": "Ali",
        "amount": 25000,
        "status": "unpaid",
        "days_overdue": 3
    }
]


# Follow-up tasks will be stored here

tasks = []


# Documents that we'll later use for RAG

company_documents = [
    """
    Invoices are due within 30 days.
    If an invoice remains unpaid for 7 additional days,
    a follow-up task should be created.
    """,

    """
    Payment reminders must remain professional and polite.
    Important client communications should be reviewed
    before being sent.
    """,

    """
    Project managers should review projects approaching
    their deadlines and create follow-up tasks when necessary.
    """
]
