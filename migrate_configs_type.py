from configs.settings import get_postgres_connection, get_mssql_connection


def fetch_configs_type_from_postgres() -> list[tuple]:
    query = """
        SELECT id, name, update_time
        FROM public.configs_type
        ORDER BY id
    """

    with get_postgres_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            rows = cur.fetchall()
            return rows


def truncate_mssql_configs_type() -> None:
    query = "DELETE FROM dbo.configs_type;"

    with get_mssql_connection() as conn:
        cur = conn.cursor()
        cur.execute(query)
        conn.commit()
        cur.close()


def insert_configs_type_to_mssql(rows: list[tuple]) -> None:
    insert_sql = """
        INSERT INTO dbo.configs_type (id, name, update_time)
        VALUES (?, ?, ?)
    """

    with get_mssql_connection() as conn:
        cur = conn.cursor()

        for row in rows:
            print(type(row[2]), row[2])  # Debug: print the type and value of update_time
            cur.execute(insert_sql, row[0], row[1], row[2])

        conn.commit()
        cur.close()


def count_mssql_configs_type() -> int:
    query = "SELECT COUNT(*) FROM dbo.configs_type;"

    with get_mssql_connection() as conn:
        cur = conn.cursor()
        cur.execute(query)
        count = cur.fetchone()[0]
        cur.close()
        return count


def main() -> None:
    try:
        print("Fetching data from PostgreSQL public.configs_type ...")
        rows = fetch_configs_type_from_postgres()
        print(f"Fetched {len(rows)} row(s) from PostgreSQL.")

        print("Clearing MSSQL dbo.configs_type ...")
        truncate_mssql_configs_type()

        print("Inserting data into MSSQL dbo.configs_type ...")
        insert_configs_type_to_mssql(rows)

        mssql_count = count_mssql_configs_type()
        print(f"MSSQL dbo.configs_type now has {mssql_count} row(s).")

        if mssql_count == len(rows):
            print("Migration success: row count matches.")
        else:
            print("Migration warning: row count does not match.")

    except Exception as exc:
        print("Migration failed.")
        print(type(exc).__name__, exc)


if __name__ == "__main__":
    main()