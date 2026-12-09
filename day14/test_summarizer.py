import pytest
from summarizer import generate_summary

def test_valid_incident():
    # Arrange
    incident = {
    "id": "INC-101",
    "priority": "High",
    "status": "Open"
    }

    # Act
    result = generate_summary(incident)
    
    # Assert
    assert result == "Incident INC-101 is High priority and is currently Open"
    
def test_invalid_incident_type():
    # Act
    with pytest.raises(TypeError):
        generate_summary(None)

def test_missing_priority():
    # Arrange
    incident = {"id": "INC-103", "status": "Open"}
    #Act
    with pytest.raises(ValueError):
        generate_summary(incident)

def test_invalid_id_type():
    incident = {"id": 123, "priority": "High", "status": "Open"}
    with pytest.raises(TypeError):
        generate_summary(incident)

def test_empty_status():
    incident = {"id": "INC-103", "priority": "High", "status": ""}
    with pytest.raises(ValueError):
        generate_summary(incident)

def test_whitespace_status():
    incident = {"id": "INC-103", "priority": "High", "status": "   "}
    with pytest.raises(ValueError):
        generate_summary(incident)

def test_invalid_priority():
    incident = {"id": "INC-103", "priority": "Banana", "status": "Open"}
    with pytest.raises(ValueError):
        generate_summary(incident)