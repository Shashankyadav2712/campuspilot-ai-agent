# CampusPilot AI — College Helpdesk Agent

A small, runnable student-support application built for the Graftcode PS11 (AI Agents & MCP) track. It demonstrates callable backend business methods plus a Streamlit interface for FAQ lookup, ticket creation, ticket tracking, and a staff queue.

> **Demo-data notice:** FAQ responses are sample guidance, not verified college policy or live university data. Replace them with approved campus information before real deployment.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Backend methods

`backend/college_service.py` contains public static methods intended to be discovered by Graftcode Gateway:

- `CollegeService.search_faq(question)`
- `CollegeService.create_ticket(student_name, category, description)`
- `CollegeService.get_ticket_status(ticket_id)`
- `CollegeService.list_open_tickets()`

## Graftcode / MCP integration

1. Create a project in the Graftcode portal and keep the generated project key private.
2. Follow the organizer's current Graftcode Gateway setup instructions to host this backend module and expose its public methods.
3. Verify that the generated `/mcp` endpoint lists the methods above.
4. Copy the generated MCP server configuration from the Graftcode Vision portal into a compatible MCP client/agent.
5. Demonstrate an agent calling `search_faq`, `create_ticket`, and `get_ticket_status` end-to-end.

The exact Gateway launch command and agent configuration are intentionally not guessed here; use the values generated for your account in the portal. This repository's local UI works independently and does not falsely claim that MCP is connected until that integration is configured and tested.

## Security

- Never commit `.env` or real project keys.
- Use `.env.example` only as a template.
- Do not collect OTPs, passwords, or full payment details.
- Ticket storage is a local JSON demo; use a database and authentication for production.

## Demo flow

1. Ask an exam/attendance/fees question in **Ask CampusPilot**.
2. Create a support ticket in **Create a ticket**.
3. Copy the generated ticket ID and check it in **Track a ticket**.
4. Show the open ticket in **Staff view**.
5. Separately demonstrate the same backend methods through the generated Graftcode MCP endpoint.
