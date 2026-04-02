"""
Duty for connecting to the PostgreSQL database.

"""

from __future__ import annotations

from configs.settings import get_postgres_connection


def main() -> None:
    query = """
        SELECT id, name, update_time
        FROM public.configs_type
        ORDER BY id
        LIMIT 10
    """

    try:
        with get_postgres_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(query)
                rows = cur.fetchall()

                print("PostgreSQL connection success.")
                print(f"Fetched {len(rows)} row(s) from public.configs_type")

                for row in rows:
                    print(row)

    except Exception as exc:
        print("PostgreSQL connection failed.")
        print(type(exc).__name__, exc)


if __name__ == "__main__":
    main()