from app.database.connection import get_connection


def create_expense(user_id: int, data):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute('insert into expenses(user_id,category_id,title,amount,date_of_expense,note) values(%s,%s,%s,%s,%s,%s) returning *'
,
                (
                    user_id,
                    data.category_id,
                    data.title,
                    data.amount,
                    data.date_of_expense,
                    data.note,
                ),
            )
            new_expense = cur.fetchone()

        conn.commit()
        return new_expense
    finally:
        conn.close()


def get_expenses(user_id: int):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "select * from expenses where user_id = %s",
                (user_id,),
            )
            return cur.fetchall()
    finally:
        conn.close()


def delete_expense(user_id: int, expense_id: int):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "delete from expenses where id = %s and user_id = %s",
                (expense_id, user_id),
            )
            deleted = cur.rowcount > 0

        conn.commit()
        return deleted
    finally:
        conn.close()

def update_expense(user_id: int, expense_id: int, data):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                'update expenses set category_id=coalesce(%s,category_id), title=coalesce(%s,title),amount=coalesce(%s,amount),date_of_expense=coalesce(%s,date_of_expense), note=coalesce(%s,note) where id=%s and user_id=%s returning *',
                (
                    data.category_id,
                    data.title,
                    data.amount,
                    data.date_of_expense,
                    data.note,
                    expense_id,
                    user_id,
                ),
            )
            updated_expense = cur.fetchone()

        conn.commit()
        return updated_expense
    finally:
        conn.close()