from connection import get_connection
from pathlib import Path

query=Path(__file__).with_name('create_database.sql').read_text()

conn=get_connection("postgres")

conn.autocommit=True

with conn.cursor() as cur:
    cur.execute(query)

conn.close()

print("database created")