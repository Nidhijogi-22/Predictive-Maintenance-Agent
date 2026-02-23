import random


def create_ticket(issue: str):
    ticket_id = f"MT-{random.randint(1000,9999)}"
    return f"✅ Ticket {ticket_id} created for: {issue}"


def send_alert(message: str):
    return f"🚨 Alert sent to engineer: {message}"
