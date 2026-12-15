import logging

logger = logging.getLogger(__name__)

def generate_summary(incident: dict[str, str]) -> str:
    """Format an incident as a one-line summary.

    Args:
        incident: A dictionary with string values for id, priority, and status.

    Returns:
        A sentence describing the incident's ID, priority, and current status.

    Raises:
        TypeError: If the incident is not a dictionary or a required value is not a string.
        ValueError: If a required field is missing or blank, or the priority is invalid.
    """

    logger.debug("Generate summary started")

    if not isinstance(incident, dict):
        logger.warning("Incident validation failed: incorrect data type")
        raise TypeError("Incident must be a dictionary.")

    for field in ("id", "priority", "status"):
        if field not in incident:
            logger.warning("Incident validation failure: Missing field %s", field)
            raise ValueError(f"Incident is missing the required field '{field}'.")

        value = incident[field]
        if not isinstance(value, str):
            logger.warning("Incident validation failed: Field must be of string type %s", field)
            raise TypeError(f"Incident field '{field}' must be a string.")
        if not value.strip():
            logger.warning("Incident validation failed: Field must not be blank %s", field)
            raise ValueError(f"Incident field '{field}' must not be blank.")

    if incident["priority"] not in ("Low", "Medium", "High", "Critical"):
        logger.warning("Incident validation failed: incorrect value of priority")
        raise ValueError("Incident priority must be Low, Medium, High, or Critical.")

    summary = f"Incident {incident['id']} is {incident['priority']} priority and is currently {incident['status']}"

    logger.info("Successfully returning the summary")
    
    return summary
