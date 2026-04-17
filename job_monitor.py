import time
from database import get_connection

def check_job_status(job_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT status FROM jobs WHERE id=?", (job_id,))
    result = cursor.fetchone()
    conn.close()

    return result[0] if result else None


def monitor_job(job_id, timeout=120):
    start_time = time.time()

    while time.time() - start_time < timeout:
        status = check_job_status(job_id)

        if status == "SUCCESS":
            return "RESOLVED"

        time.sleep(5)

    return "FAILED"