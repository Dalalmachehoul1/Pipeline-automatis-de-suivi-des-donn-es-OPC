
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine


def get_engine(database_url) -> Engine:
    return create_engine(database_url, pool_pre_ping=True)


def load_fronts(df: pd.DataFrame, engine: Engine) -> int:
    if df.empty:
        return 0

    keys = df[
        ["toarc", "front", "semaine", "activite"]
    ].drop_duplicates()

    with engine.begin() as connection:
        for _, row in keys.iterrows():
            connection.execute(
                text("""
                    DELETE FROM fact_suivi_fronts
                    WHERE toarc = :toarc
                    AND front = :front
                    AND semaine = :semaine
                    AND activite = :activite
                """),
                row.to_dict(),
            )

        df.to_sql(
            "fact_suivi_fronts",
            connection,
            if_exists="append",
            index=False,
            method="multi",
        )

    return len(df)
