"""Local SQL injection validation harness.
Uses an in-memory SQLite database only.
"""

import sqlite3

def vulnerable_query(name: str) -> str:
    return f"select * from users where name = '{name}'"

def safe_query(name: str) -> tuple[str, tuple[str]]:
    return "select * from users where name = ?", (name,)

def main() -> None:
    payload = "alice' OR '1'='1"
    conn = sqlite3.connect(':memory:')
    conn.execute('create table users(name text)')
    conn.executemany('insert into users(name) values (?)', [('alice',), ('bob',)])
    vulnerable_sql = vulnerable_query(payload)
    safe_sql, params = safe_query(payload)
    print('Payload:', payload)
    print('Vulnerable SQL:', vulnerable_sql)
    print('Vulnerable row count:', len(conn.execute(vulnerable_sql).fetchall()))
    print('Safe row count:', len(conn.execute(safe_sql, params).fetchall()))

if __name__ == '__main__':
    main()