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
    if not isinstance(incident, dict):
        raise TypeError("Incident must be a dictionary.")

    for field in ("id", "priority", "status"):
        if field not in incident:
            raise ValueError(f"Incident is missing the required field '{field}'.")

        value = incident[field]
        if not isinstance(value, str):
            raise TypeError(f"Incident field '{field}' must be a string.")
        if not value.strip():
            raise ValueError(f"Incident field '{field}' must not be blank.")

    if incident["priority"] not in ("Low", "Medium", "High", "Critical"):
        raise ValueError("Incident priority must be Low, Medium, High, or Critical.")

    summary = f"Incident {incident['id']} is {incident['priority']} priority and is currently {incident['status']}"
    return summary
