import pandas as pd

REQUIRED_COLUMNS = [
    "TOARC", "Front", "Semaine", "Activite",
    "Volume total", "Realise", "Prevision",
]

def validate_data(df: pd.DataFrame):
    if df.empty:
        return df.copy(), pd.DataFrame(
            [{"ligne": None, "anomalie": "Aucune donnée extraite"}]
        )

    work = df.copy()
    missing = [col for col in REQUIRED_COLUMNS if col not in work.columns]
    if missing:
        raise ValueError(f"Colonnes obligatoires absentes : {missing}")

    issues = []
    bad_indexes = set()

    for col in ["TOARC", "Front", "Semaine", "Activite"]:
        work[col] = work[col].astype("string").str.strip()

    for col in ["Volume total", "Realise", "Prevision"]:
        work[col] = pd.to_numeric(work[col], errors="coerce")

    for idx, row in work.iterrows():
        excel_row = idx + 2

        for col in REQUIRED_COLUMNS:
            if pd.isna(row[col]) or row[col] == "":
                issues.append({"ligne": excel_row, "anomalie": f"{col} manquant"})
                bad_indexes.add(idx)

        for col in ["Volume total", "Realise", "Prevision"]:
            if pd.isna(row[col]):
                issues.append({"ligne": excel_row, "anomalie": f"{col} non numérique"})
                bad_indexes.add(idx)
            elif row[col] < 0:
                issues.append({"ligne": excel_row, "anomalie": f"{col} négatif"})
                bad_indexes.add(idx)

        if pd.notna(row["Realise"]) and pd.notna(row["Volume total"]):
            if row["Realise"] > row["Volume total"]:
                issues.append({
                    "ligne": excel_row,
                    "anomalie": "Réalisé supérieur au volume total",
                })
                bad_indexes.add(idx)

    duplicate_mask = work.duplicated(
        subset=["TOARC", "Front", "Semaine", "Activite"],
        keep="first",
    )
    for idx in work.index[duplicate_mask]:
        issues.append({
            "ligne": idx + 2,
            "anomalie": "Doublon TOARC/Front/Semaine/Activite",
        })
        bad_indexes.add(idx)

    valid = work.loc[~work.index.isin(bad_indexes)].copy()
    return valid, pd.DataFrame(issues, columns=["ligne", "anomalie"])
