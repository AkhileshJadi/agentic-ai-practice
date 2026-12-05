from summarizer import generate_summary
from incident_service import get_incident


def main() -> None:
    """Print summaries for two sample incidents."""
    incident = get_incident()
    incident2 = {
        "id": "INC-102",
        "priority": "Critical",
        "status": "In Progress",
    }
    summary = generate_summary(incident)
    print(summary)
    print(generate_summary(incident2))


if __name__ == "__main__":
    main()
