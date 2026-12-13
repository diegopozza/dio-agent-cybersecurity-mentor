import sqlite3


def authenticate_vulnerable(username: str, password: str) -> bool:
    """Exemplo didático vulnerável a SQL Injection por concatenação direta de strings."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (id INTEGER, username TEXT, password TEXT)")
    cursor.execute("INSERT INTO users VALUES (1, 'admin', 'secret123')")

    # Falha intencional para laboratório de AppSec: entrada concatenada diretamente na query SQL.
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()
    return user is not None


if __name__ == "__main__":
    print("Teste legítimo:", authenticate_vulnerable("admin", "secret123"))
    print("Teste de bypass (SQLi):", authenticate_vulnerable("admin' --", "qualquer"))
