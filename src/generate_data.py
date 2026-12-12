import pandas as pd
from src.config import RAW_DIR

TOARCS = [
    "TOARC1", "TOARC2", "TOARC3", "TOARC3_BIS",
    "TOARC4", "TOARC5", "TOARC6", "TOARC7",
]

def generate_reports() -> None:
    for index, toarc in enumerate(TOARCS, start=1):
        folder = RAW_DIR / toarc
        folder.mkdir(parents=True, exist_ok=True)

        fronts = pd.DataFrame([
            {
                "TOARC": toarc,
                "Front": f"F{i}",
                "Semaine": "S37-2026",
                "PK debut": f"{180 + index * 5 + i}+000",
                "PK fin": f"{185 + index * 5 + i}+000",
                "Activite": "Terrassement",
                "Volume total": 400000 + i * 25000 + index * 10000,
                "Realise": 250000 + i * 18000 + index * 5000,
                "Prevision": 270000 + i * 17000 + index * 6000,
            }
            for i in range(1, 4)
        ])

        # Anomalie volontaire : elle doit être détectée par le contrôle qualité.
        if toarc == "TOARC6":
            fronts.loc[2, "Realise"] = fronts.loc[2, "Volume total"] + 1000

        prerequis = pd.DataFrame([
            {"TOARC": toarc, "Prerequis": "PST", "Objectif_ml": 12000,
             "Prevision_ml": 9800, "Realise_ml": 9500, "Semaine": "S37-2026"},
            {"TOARC": toarc, "Prerequis": "CDR", "Objectif_ml": 9000,
             "Prevision_ml": 7000, "Realise_ml": 6500, "Semaine": "S37-2026"},
        ])

        output = folder / f"rapport_{toarc}_S37_2026.xlsx"
        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            fronts.to_excel(writer, sheet_name="Suivi_Fronts", index=False)
            prerequis.to_excel(writer, sheet_name="Prerequis", index=False)
        print(f"Rapport créé : {output}")

if __name__ == "__main__":
    generate_reports()
