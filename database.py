# database.py
import sqlite3
import random

DB_PATH = "support_tickets.db"

def init_db():
    """Creates the support_tickets table if it doesn't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS support_tickets (
            ticket_id TEXT PRIMARY KEY,
            customer_name TEXT,
            issue TEXT,
            status TEXT DEFAULT 'Unresolved'
        )
    """)
    conn.commit()
    conn.close()

def create_ticket(customer_name, issue):
    """Inserts a new unresolved ticket. Returns the ticket ID."""
    ticket_id = str(random.randint(100000, 999999))  # 6-digit unique ID
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO support_tickets (ticket_id, customer_name, issue, status) VALUES (?, ?, ?, ?)",
        (ticket_id, customer_name, issue, "Unresolved")
    )
    conn.commit()
    conn.close()
    return ticket_id

def get_ticket_status(ticket_id):
    """Looks up a ticket by ID and returns its status."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT status FROM support_tickets WHERE ticket_id = ?", (ticket_id,))
    row = cursor.fetchone()
    conn.close()
    return row[0] if row else None