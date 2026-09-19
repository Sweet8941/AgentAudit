import os
import sqlite3


API_KEY = "demo_secret_token_12345"


def search_user(name):
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    return cursor.execute(f"select * from users where name = '{name}'")


def ping_host(host):
    return os.system("ping " + host)

