import duckdb
import pandas as pd

from ..configuration import DUCKDB_PATH


def load_data() -> pd.DataFrame:
    with duckdb.connect(DUCKDB_PATH) as conn:
        df = conn.sql("SELECT * FROM main.most_starred").df()
        return df


def list_languages() -> list[str]:
    with duckdb.connect(DUCKDB_PATH) as conn:
        languages = (
            conn.sql(
                "SELECT language FROM main.most_starred WHERE language IS NOT NULL"
            )
            .df()["language"]
            .unique()
            .tolist()
        )

        languages.append("All")
        languages.sort()
        return languages


def list_licenses() -> list[str]:
    with duckdb.connect(DUCKDB_PATH) as conn:
        languages = (
            conn.sql("SELECT license FROM main.most_starred WHERE license IS NOT NULL")
            .df()["license"]
            .unique()
            .tolist()
        )

        languages.append("All")
        languages.sort()
        return languages
