from pathlib import Path
from connection import get_connection

query = Path(__file__).with_name("schema.sql").read_text(encoding="utf-8")

conn = get_connection()
try:
    with conn.cursor() as cur:
        cur.execute(query)
    conn.commit()
    print("Tables created successfully")
finally:
    conn.close()