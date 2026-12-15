import logging
import os

from summarizer import generate_summary
from incident_service import get_incident
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

def main() -> None:
    """Print summaries for two sample incidents."""
    logger.info("Application started")
    incident = get_incident()
    incident2 = {
        "id": "INC-102",
        "priority": "Critical",
        "status": "In Progress",
    }
    summary = generate_summary(incident)
    print(summary)
    print(generate_summary(incident2))
    logger.info("Application completed successfully")


if __name__ == "__main__":
    load_dotenv()

    log_level = os.getenv("LOG_LEVEL", "INFO").upper()

    if log_level not in ("DEBUG","INFO","WARNING","ERROR","CRITICAL"):
        raise ValueError("Invalid logging level")
    
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    )
    main()