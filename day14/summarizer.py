def generate_summary(incident):
    summary = f"Incident {incident["id"]} is {incident["priority"]} priority and is currently {incident["status"]}"
    return summary
