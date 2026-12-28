from app.database.connection import get_connection
from fastapi import HTTPException

def create_category(userid:int,data):
    conn=get_connection()
    with conn.cursor() as cur:
        cur.execute('select * from users where id=%s',(userid,))
        user=cur.fetchone()




        cur.execute('select * from categories where name=%s',(data.name,))
        category=cur.fetchone()
        if category:
            return "category already exists"

        cur.execute('insert into categories (user_id,name) values(%s,%s)returning *',(userid,data.name),)

        new_category=cur.fetchone()

        conn.commit()
        conn.close()
        return new_category


def get_categories(user_id:int):
    conn=get_connection()

    with conn.cursor() as cur:
        cur.execute('select * from categories where user_id=%s',(user_id,))

        return cur.fetchall()


def delete_category(user_id: int, category_id: int):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM categories WHERE id = %s AND user_id = %s",
                (category_id, user_id),
            )
            deleted = cur.rowcount > 0
            conn.commit()
            return deleted
    finally:
        conn.close()


def update_category(user_id: int, category_id: int, data):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute('update categories set name=%s where id=%s and user_id=%s returning *',(data.name,category_id,user_id))

            updated_category = cur.fetchone()

        conn.commit()
        return updated_category
    finally:
        conn.close()