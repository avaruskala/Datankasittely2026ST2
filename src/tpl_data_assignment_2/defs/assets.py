import dagster as dg
import duckdb
import filelock
import kagglehub

from ...configuration import DUCKDB_PATH


def serialize_duckdb_query(sql: str):
    """Execute SQL statement with file lock to guarantee cross-process concurrency."""
    lock_path = f"{DUCKDB_PATH}.lock"
    with filelock.FileLock(lock_path):
        conn = duckdb.connect(DUCKDB_PATH)
        try:
            return conn.execute(sql)
        finally:
            conn.close()


def import_url_to_duckdb(url: str, table_name: str):
    create_query = f"""
        create or replace table {table_name} as (
            select * from read_csv_auto('{url}')
        )
    """

    serialize_duckdb_query(create_query)


@dg.asset
def most_starred(context: dg.AssetExecutionContext):
    src_path = kagglehub.dataset_download("edudev-commons-org/github-repositories")
    src_path = src_path + "/github_repositories.csv"

    import_url_to_duckdb(
        url=src_path,
        table_name="main.most_starred",
    )
