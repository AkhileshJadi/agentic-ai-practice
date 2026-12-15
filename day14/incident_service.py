import logging

logger = logging.getLogger(__name__)

def get_incident() -> dict[str, str]:
    """Return a sample incident with its ID, priority, and status."""
    logger.debug("Preparing sample incident")
    incident = {"id": "INC-101","priority": "High","status": "Open"}
    logger.info("Sample incident retrieved successfully")
    return incident
