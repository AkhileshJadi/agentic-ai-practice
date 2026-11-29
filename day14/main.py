from summarizer import generate_summary
from incident_service import get_incident

incident = get_incident()
incident2= {
    "id": "INC-102",
    "priority": "Critical",
    "status": "In Progress"
}
summary = generate_summary(incident)
print(summary)
print(generate_summary(incident2))
