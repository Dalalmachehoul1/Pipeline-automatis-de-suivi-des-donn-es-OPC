import pandas as pd

def summarize_kpis(df: pd.DataFrame) -> pd.DataFrame:
    columns = [
        "toarc", "volume_total", "realise",
        "avancement_pct", "nb_alertes",
    ]
    if df.empty:
        return pd.DataFrame(columns=columns)

    summary = (
        df.groupby("toarc", as_index=False)
        .agg(
            volume_total=("volume_total", "sum"),
            realise=("realise", "sum"),
            nb_alertes=(
                "statut",
                lambda values: values.isin(["A surveiller", "Critique"]).sum(),
            ),
        )
    )

    denominator = summary["volume_total"].where(summary["volume_total"] != 0)
    summary["avancement_pct"] = (
        summary["realise"].div(denominator).mul(100).round(2)
    )
    return summary[columns]
