def auto_triage(issue, kb_solution):
    return {
        "assigned_to": "L2 Support Team",
        "priority": "High",
        "recommended_solution": kb_solution,
        "status": "ESCALATED"
    }