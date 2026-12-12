from datetime import datetime
import logging
import pandas as pd
from sqlalchemy import text

from src.config import RAW_DIR, REPORT_DIR, LOG_DIR, DATABASE_URL, ROOT_DIR
from src.extraction.extract import extract_reports
from src.validation.validate import validate_data
from src.transformation.transform import transform_fronts
from src.analytics.kpi import summarize_kpis
from src.loading.load import get_engine, load_fronts

def create_tables(engine):
    schema_path = ROOT_DIR / "database" / "schema.sql"
    statements = [
        statement.strip()
        for statement in schema_path.read_text(encoding="utf-8").split(";")
        if statement.strip()
    ]
    with engine.begin() as connection:
        for statement in statements:
            connection.execute(text(statement))

def main():
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=LOG_DIR / "pipeline.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    raw, extraction_errors = extract_reports(RAW_DIR)
    if raw.empty:
        raise RuntimeError(
            "Aucun rapport trouvé. Exécutez d'abord : python -m src.generate_data"
        )

    valid, anomalies = validate_data(raw)
    transformed = transform_fronts(valid)
    kpis = summarize_kpis(transformed)

    engine = get_engine(DATABASE_URL)
    create_tables(engine)
    loaded = load_fronts(transformed, engine)

    output = REPORT_DIR / f"rapport_opc_{datetime.now():%Y%m%d_%H%M%S}.xlsx"
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        transformed.to_excel(writer, sheet_name="02_SUIVI_FRONTS", index=False)
        kpis.to_excel(writer, sheet_name="00_DASHBOARD_KPI", index=False)
        anomalies.to_excel(writer, sheet_name="11_ANOMALIES", index=False)
        pd.DataFrame({"erreur_extraction": extraction_errors}).to_excel(
            writer, sheet_name="ERREURS_IMPORT", index=False
        )

    logging.info(
        "Pipeline terminé : %s lignes chargées ; %s anomalies",
        loaded, len(anomalies),
    )
    print(f"Pipeline terminé : {loaded} lignes chargées.")
    print(f"Anomalies détectées : {len(anomalies)}.")
    print(f"Rapport Excel : {output}")

if __name__ == "__main__":
    main()
