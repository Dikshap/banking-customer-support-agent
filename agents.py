# agents.py
import os
import re
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from database import create_ticket, get_ticket_status

load_dotenv()
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.3)

# ── Agent 1: Classifier ──────────────────────────────────────────────
def classifier_agent(user_message: str) -> str:
    """
    Classifies the message as:
    'positive_feedback', 'negative_feedback', or 'query'
    """
    prompt = f"""
You are a banking customer support classifier.
Classify the following message into exactly one of these categories:
- positive_feedback
- negative_feedback
- query

Message: "{user_message}"

Reply with ONLY the category name, nothing else.
"""
    result = llm.invoke(prompt).content.strip().lower()
    # Normalize in case model adds extra words
    if "positive" in result:
        return "positive_feedback"
    elif "negative" in result:
        return "negative_feedback"
    else:
        return "query"


# ── Agent 2: Feedback Handler ────────────────────────────────────────
def positive_feedback_handler(customer_name: str) -> str:
    """Generates a warm thank-you response."""
    prompt = f"""
Generate a warm, personalized thank-you message for a banking customer named {customer_name}.
Keep it one sentence, professional and friendly.
Format: "Thank you for your kind words, [Name]! ..."
"""
    return llm.invoke(prompt).content.strip()


def negative_feedback_handler(customer_name: str, issue: str) -> str:
    """Creates a support ticket and returns an empathetic response."""
    ticket_id = create_ticket(customer_name, issue)
    return (
        f"We apologize for the inconvenience, {customer_name}. "
        f"A new ticket #{ticket_id} has been generated, "
        f"and our team will follow up shortly."
    )


# ── Agent 3: Query Handler ───────────────────────────────────────────
def query_handler_agent(user_message: str) -> str:
    """Extracts ticket number from message and returns its status."""
    # Extract 6-digit ticket number from the message
    match = re.search(r'\b\d{6}\b', user_message)
    if not match:
        return "I couldn't find a ticket number in your message. Please provide a 6-digit ticket ID."
    
    ticket_id = match.group()
    status = get_ticket_status(ticket_id)
    
    if status:
        return f"Your ticket #{ticket_id} is currently marked as: {status}."
    else:
        return f"No ticket found with ID #{ticket_id}. Please check the number and try again."