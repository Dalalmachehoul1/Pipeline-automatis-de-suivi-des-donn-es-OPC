import pandas as pd
from src.validation.validate import validate_data

def test_validation_flags_realized_above_total():
    source = pd.DataFrame([{
        "TOARC": "TOARC1",
        "Front": "F1",
        "Semaine": "S37",
        "Activite": "Terrassement",
        "Volume total": 100,
        "Realise": 120,
        "Prevision": 90,
        "source_file": "test.xlsx",
    }])

    valid, issues = validate_data(source)
    assert valid.empty
    assert any(
        "supérieur au volume total" in message
        for message in issues["anomalie"]
    )
