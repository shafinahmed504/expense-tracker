from app.database.connection import get_connection


def create_budget(user_id: int, data):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                insert into budgets (user_id, category_id, month, amount)
                values (%s, %s, %s, %s)
                returning *
                """,
                (user_id, data.category_id, data.month, data.amount),
            )
            new_budget = cur.fetchone()

        conn.commit()
        return new_budget
    finally:
        conn.close()


def get_budgets(user_id: int):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "select * from budgets where user_id = %s",
                (user_id,),
            )
            return cur.fetchall()
    finally:
        conn.close()


def delete_budget(user_id: int, budget_id: int):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "delete from budgets where id = %s and user_id = %s",
                (budget_id, user_id),
            )
            deleted = cur.rowcount > 0

        conn.commit()
        return deleted
    finally:
        conn.close()


def update_budget(user_id: int, budget_id: int, data):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                update budgets
                set category_id = %s, month = %s, amount = %s
                where id = %s and user_id = %s
                returning *
                """,
                (data.category_id, data.month, data.amount, budget_id, user_id),
            )
            updated_budget = cur.fetchone()

        conn.commit()
        return updated_budget
    finally:
        conn.close()