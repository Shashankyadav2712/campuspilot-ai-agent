import streamlit as st
from backend.college_service import CollegeService

st.set_page_config(page_title="CampusPilot AI", page_icon="🎓", layout="wide")
st.title("🎓 CampusPilot AI")
st.caption("Student support assistant · PS11 AI Agents & MCP MVP")
st.info("Hackathon demo: answers below use sample FAQ content, not live college records.")
faq_tab, ticket_tab, status_tab, staff_tab = st.tabs(["Ask CampusPilot", "Create a ticket", "Track a ticket", "Staff view"])
with faq_tab:
    q=st.text_input("What do you need help with?", placeholder="e.g. How can I check my exam timetable?")
    if st.button("Search FAQs", type="primary") and q:
        result=CollegeService.search_faq(q)
        st.write(result["answer"])
        if not result["found"]: st.caption("You can create a ticket in the next tab.")
with ticket_tab:
    with st.form("ticket_form"):
        name=st.text_input("Student name")
        category=st.selectbox("Category", ["Examination", "Attendance", "Fees", "Library", "Technical", "Other"])
        desc=st.text_area("Describe your issue")
        submitted=st.form_submit_button("Create support ticket")
    if submitted:
        r=CollegeService.create_ticket(name, category, desc)
        if r.get("success"):
            st.success(f"Ticket created: {r['ticket']['ticket_id']}")
            st.warning("Save this ID to track your request.")
        else: st.error(r.get("error"))
with status_tab:
    tid=st.text_input("Ticket ID", placeholder="CP-YYYYMMDDHHMMSS")
    if st.button("Check status") and tid:
        r=CollegeService.get_ticket_status(tid)
        st.json(r.get("ticket") if r.get("found") else r)
with staff_tab:
    r=CollegeService.list_open_tickets()
    st.metric("Open tickets", r["count"])
    st.dataframe(r["tickets"], use_container_width=True)
