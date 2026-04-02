from __future__ import annotations

from configs.settings import get_mssql_connection, print_installed_odbc_drivers


def main() -> None:
    try:
        print_installed_odbc_drivers()

        with get_mssql_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT DB_NAME() AS current_db;")
            row = cur.fetchone()

            print("MSSQL connection success.")
            print("Current DB:", row[0])

            cur.execute("""
                SELECT TABLE_SCHEMA, TABLE_NAME
                FROM INFORMATION_SCHEMA.TABLES
                WHERE TABLE_TYPE = 'BASE TABLE'
                ORDER BY TABLE_SCHEMA, TABLE_NAME;
            """)
            tables = cur.fetchall()

            print(f"Found {len(tables)} table(s).")
            for table in tables[:20]:
                print(table)

            cur.close()

    except Exception as exc:
        print("MSSQL connection failed.")
        print(type(exc).__name__, exc)


if __name__ == "__main__":
    main()