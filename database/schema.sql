CREATE TABLE IF NOT EXISTS fact_suivi_fronts (
    id BIGSERIAL PRIMARY KEY,
    toarc TEXT NOT NULL,
    front TEXT NOT NULL,
    semaine TEXT NOT NULL,
    pk_debut TEXT,
    pk_fin TEXT,
    activite TEXT NOT NULL,
    volume_total NUMERIC(18,2),
    realise NUMERIC(18,2),
    prevision NUMERIC(18,2),
    avancement_pct NUMERIC(8,2),
    ecart NUMERIC(18,2),
    ecart_pct NUMERIC(8,2),
    statut TEXT,
    source_file TEXT NOT NULL,
    imported_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_suivi_front UNIQUE (toarc, front, semaine, activite)
);

CREATE TABLE IF NOT EXISTS etl_runs (
    id BIGSERIAL PRIMARY KEY,
    started_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    finished_at TIMESTAMPTZ,
    status TEXT NOT NULL,
    files_read INTEGER NOT NULL DEFAULT 0,
    rows_loaded INTEGER NOT NULL DEFAULT 0,
    anomalies INTEGER NOT NULL DEFAULT 0,
    message TEXT
);
