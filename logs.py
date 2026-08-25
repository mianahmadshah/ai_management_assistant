from datetime import datetime


logs = []


def log_action(action: str, details: dict):
    entry = {
        "time": datetime.now().isoformat(timespec="seconds"),
        "action": action,
        "details": details
    }

    logs.append(entry)

    return entry
def get_logs():
    """Return all recorded system actions."""

    return logs