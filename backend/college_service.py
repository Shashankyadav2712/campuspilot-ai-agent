"""Public backend methods intended for Graftcode Gateway discovery.
Keep methods public and business logic here; configure Gateway per organizer docs.
"""
from datetime import datetime, timezone
import json, os

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
TICKETS_FILE = os.path.join(DATA_DIR, "tickets.json")
FAQS = {
    "exam": "Please check the official college notice/ERP for the latest exam timetable. This demo does not claim live university data.",
    "attendance": "For attendance corrections, contact your subject faculty or department office with your roll number and supporting proof.",
    "library": "For library hours, book availability, and renewals, contact the college library. Replace this demo answer with verified campus details.",
    "fees": "For fee receipts, dues, or payment issues, contact the accounts office. Never share OTPs or full bank details in a support ticket.",
    "syllabus": "Use the latest syllabus published by your university/department. Ask your faculty to confirm any revised units.",
}

class CollegeService:
    @staticmethod
    def search_faq(question: str) -> dict:
        """Find a relevant demo FAQ answer for a student question."""
        q = (question or "").lower()
        for key, answer in FAQS.items():
            if key in q:
                return {"found": True, "topic": key, "answer": answer}
        return {"found": False, "answer": "I couldn't find a verified answer. Create a support ticket and the college team can follow up."}

    @staticmethod
    def create_ticket(student_name: str, category: str, description: str) -> dict:
        """Create a student support ticket and return its tracking ID."""
        if not student_name or not category or not description:
            return {"success": False, "error": "student_name, category and description are required"}
        os.makedirs(DATA_DIR, exist_ok=True)
        try:
            with open(TICKETS_FILE, encoding="utf-8") as f: tickets = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError): tickets = []
        ticket_id = f"CP-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}"
        ticket = {"ticket_id": ticket_id, "student_name": student_name.strip(), "category": category.strip(), "description": description.strip(), "status": "OPEN", "created_at": datetime.now(timezone.utc).isoformat()}
        tickets.append(ticket)
        with open(TICKETS_FILE, "w", encoding="utf-8") as f: json.dump(tickets, f, indent=2)
        return {"success": True, "ticket": ticket}

    @staticmethod
    def get_ticket_status(ticket_id: str) -> dict:
        """Look up a support ticket by its tracking ID."""
        try:
            with open(TICKETS_FILE, encoding="utf-8") as f: tickets = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError): tickets = []
        for ticket in tickets:
            if ticket["ticket_id"].lower() == (ticket_id or "").lower():
                return {"found": True, "ticket": ticket}
        return {"found": False, "message": "Ticket not found. Check the ID and try again."}

    @staticmethod
    def list_open_tickets() -> dict:
        """List open tickets for a staff dashboard demo."""
        try:
            with open(TICKETS_FILE, encoding="utf-8") as f: tickets = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError): tickets = []
        return {"tickets": [t for t in tickets if t.get("status") == "OPEN"], "count": sum(t.get("status") == "OPEN" for t in tickets)}
