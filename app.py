import streamlit as st
from database import init_db
from incident_manager import create_incident, process_incident

init_db()

st.title("🚀 GenAI Incident Automation System")

job_name = st.text_input("Enter Job Name")

if st.button("Create Incident"):
    job_id = create_incident(job_name)
    st.success(f"Incident created with Job ID: {job_id}")

    with st.spinner("Processing incident..."):
        result = process_incident(job_id, job_name)

    st.subheader("Result")
    st.json(result)