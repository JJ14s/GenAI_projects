from database import get_connection
from job_monitor import monitor_job
from rag_kb import get_kb_solution
from triage import auto_triage


def create_incident(job_name):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO jobs (job_name, status) VALUES (?, ?)",
        (job_name, "FAILED")
    )
    job_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return job_id


def process_incident(job_id, job_name):
    status = monitor_job(job_id)

    if status == "RESOLVED":
        return {"status": "AUTO-RESOLVED"}

    kb_solution = get_kb_solution(job_name)
    triage_result = auto_triage(job_name, kb_solution)

    return triage_result