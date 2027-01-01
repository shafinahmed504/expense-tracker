from app.database.connection import get_connection


def monthly_spending_by_category(user_id:int,month):
    try:
        conn=get_connection()
        with conn.cursor() as cur:
            cur.execute("select date_trunc('month',date_of_expense) as month,name as category_name,sum(amount) as total from expenses join categories on expenses.category_id=categories.id and expenses.user_id=categories.user_id where expenses.user_id=%s and date_trunc('month',expenses.date_of_expense)::date=%s group by(categories.name,date_trunc('month',date_of_expense))",(user_id,month))

            return cur.fetchall()
    finally:
        conn.close()
