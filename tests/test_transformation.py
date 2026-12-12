
import pandas as pd

from src.transformation.transform import transform_fronts


def create_source(realise=80, prevision=90, volume_total=100):
    return pd.DataFrame([{
        "TOARC": "TOARC1",
        "Front": "F1",
        "Semaine": "S37-2026",
        "PK debut": "185+000",
        "PK fin": "190+000",
        "Activite": "Terrassement",
        "Volume total": volume_total,
        "Realise": realise,
        "Prevision": prevision,
        "source_file": "test.xlsx",
    }])


def test_transform_calculates_progress_and_gap():
    result = transform_fronts(create_source())

    assert result.loc[0, "avancement_pct"] == 80
    assert result.loc[0, "ecart"] == -10
    assert result.loc[0, "statut"] == "A surveiller"


def test_zero_forecast_does_not_crash():
    result = transform_fronts(create_source(realise=0, prevision=0))

    assert result.loc[0, "ecart"] == 0
    assert pd.isna(result.loc[0, "ecart_pct"])


def test_compliant_status():
    result = transform_fronts(
        create_source(realise=96, prevision=100)
    )

    assert result.loc[0, "statut"] == "Conforme"


def test_critical_status():
    result = transform_fronts(
        create_source(realise=70, prevision=100)
    )

    assert result.loc[0, "statut"] == "Critique"


def test_progress_percentage():
    result = transform_fronts(
        create_source(realise=50, prevision=80, volume_total=100)
    )

    assert result.loc[0, "avancement_pct"] == 50
