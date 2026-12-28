from app.database.connection import get_connection


def get_users():
    conn=get_connection()


    try:
        with conn.cursor() as cur:
            cur.execute("select * from users")
            return cur.fetchall()
    finally:
        conn.close()



def get_users_by_id(id:int):
    conn=get_connection()

    try:
        with conn.cursor() as cur:
            cur.execute('select * from users where id=%s',(id,))
            return cur.fetchone()
    finally:
        conn.close()

def delete_user(id:int):
    conn=get_connection()

    try:
        with conn.cursor() as cur:
            cur.execute('delete from users where id=%s',(id,))
            conn.commit()
            
    finally:
        conn.close()


        
        