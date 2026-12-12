import pandas as pd

def transform_fronts(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df.copy()

    result = df.rename(columns={
        "TOARC": "toarc",
        "Front": "front",
        "Semaine": "semaine",
        "PK debut": "pk_debut",
        "PK fin": "pk_fin",
        "Activite": "activite",
        "Volume total": "volume_total",
        "Realise": "realise",
        "Prevision": "prevision",
    }).copy()

    for col in ["volume_total", "realise", "prevision"]:
        result[col] = pd.to_numeric(result[col], errors="coerce")

    denominator_total = result["volume_total"].where(result["volume_total"] != 0)
    denominator_forecast = result["prevision"].where(result["prevision"] != 0)

    result["avancement_pct"] = (
        result["realise"].div(denominator_total).mul(100).round(2)
    )
    result["ecart"] = (result["realise"] - result["prevision"]).round(2)
    result["ecart_pct"] = (
        result["ecart"].div(denominator_forecast).mul(100).round(2)
    )

    def determine_status(value):
        if pd.isna(value):
            return "Non calculable"
        if value >= -5:
            return "Conforme"
        if value >= -15:
            return "A surveiller"
        return "Critique"

    result["statut"] = result["ecart_pct"].apply(determine_status)
    result["source_file"] = result["source_file"].astype(str)

    return result[[
        "toarc", "front", "semaine", "pk_debut", "pk_fin", "activite",
        "volume_total", "realise", "prevision", "avancement_pct",
        "ecart", "ecart_pct", "statut", "source_file",
    ]]
