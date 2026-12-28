import psycopg
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

query=Path(__file__).with_name("create_database.sql").read_text()
load_dotenv()


def get_connection(dbname=os.getenv("DB_NAME")):
    conn = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    return conn