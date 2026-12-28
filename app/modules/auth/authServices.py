from app.database.connection import  get_connection
import bcrypt
import jwt
from dotenv import load_dotenv
import os
from datetime import datetime, timedelta, timezone
load_dotenv()

def sign_up(data):
    password_hash=bcrypt.hashpw(data.password.encode('utf-8'),bcrypt.gensalt()).decode('utf-8')
    created_at=datetime.now()

    conn=get_connection()

    with conn.cursor() as cur:
        cur.execute('insert into users (name,email,password_hash) values(%s,%s,%s) returning id,name,email,created_at',(data.name,data.email,password_hash))

        new_user=cur.fetchone()

        conn.commit()
        conn.cursor()


        return new_user


def login(data):
    conn=get_connection()
    secret_key = os.getenv("SECRET_KEY")
    algorithm = os.getenv("ALGORITHM")

    with conn.cursor() as cur:
        cur.execute('select * from users where email=%s',(data.email,))

        user=cur.fetchone()

        if user is None:return None

        fetched_password=user[3]

        if not bcrypt.checkpw(
            (data.password).encode('utf-8'),
            (fetched_password).encode('utf-8')
        ):return None

        token=jwt.encode(
      {
    "sub": str(user[0]),
    "role": user[5],  # must be the role column, a string
    "exp": datetime.now(timezone.utc) + timedelta(minutes=30),
    },
        secret_key,
        algorithm=algorithm


        )

        conn.close()

        return {"access token":token}
            


    