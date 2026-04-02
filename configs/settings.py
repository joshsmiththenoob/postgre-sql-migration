"""
Initialize settings of PostgreSQL and MSSQL databases.

"""

import os
from pathlib import Path
from dataclasses import dataclass


import psycopg
import pyodbc
from dotenv import load_dotenv

# # BASE_DIR = Path(__file__).resolve().parent
# # load_dotenv(BASE_DIR / ".env")
# load_dotenv()
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")



## dataclass : don't need to write __init__ method anymore!! Also we can use type hints for better code readaility and maintainability.
@dataclass 
class PostgresConfig:
    host: str
    port: int
    db: str
    user: str
    password: str


@dataclass 
class MSSQLConfig:
    driver: str
    server: str
    db: str
    user: str
    password: str
    trusted_connection: str
    trusted_server_certificate: str

print("PG_HOST =", os.getenv("POSTGRES_HOST"))
print("PG_PORT =", os.getenv("POSTGRES_PORT"))
print("PG_DB =", os.getenv("POSTGRES_DB"))
print("PG_USER =", os.getenv("POSTGRES_USER"))

def get_postgres_config() -> PostgresConfig:
    return PostgresConfig(
        host=os.getenv("POSTGRES_HOST"),
        port=int(os.getenv("POSTGRES_PORT", 5432)),
        db=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
    )


def get_mssql_config() -> MSSQLConfig:
    return MSSQLConfig(
        driver=os.getenv("MSSQL_DRIVER"),
        server=os.getenv("MSSQL_SERVER"),
        db=os.getenv("MSSQL_DB"),
        user=os.getenv("MSSQL_USER"),
        password=os.getenv("MSSQL_PASSWORD"),
        trusted_connection=os.getenv("MSSQL_TRUSTED_CONNECTION", "no"),
        trusted_server_certificate=os.getenv("MSSQL_TRUST_SERVER_CERTIFICATE", "no")
    )


def get_postgres_connection() -> psycopg.Connection:
    config = get_postgres_config()
    print(config.host)
    return psycopg.connect(
        host=config.host,
        port=config.port,
        dbname=config.db,
        user=config.user,
        password=config.password,
    )


def get_mssql_connection() -> pyodbc.Connection:
    config = get_mssql_config()

    parts = [
        f"DRIVER= {{{config.driver}}}",
        f"SERVER={config.server}",
        f"DATABASE={config.db}",
        f"TrustServerCertificate={config.trusted_server_certificate}",
    ]


    # if trusted connection is enable or not
    if (config.trusted_connection.lower() == "yes"):
        parts.append("Trusted_Connection=yes")
    else:
        # if trusted connection is not enabled: then we need to provide username and password
        parts.append(f"UID={config.user}")
        parts.append(f"PWD={config.password}")

    connection_str = ';'.join(parts) # insert ';' between every element in list

    return pyodbc.connect(connection_str)


def print_installed_odbc_drivers() -> None:
    print("Installed ODBC Drivers:")
    for driver in pyodbc.drivers():
        print(f" - {driver}")

