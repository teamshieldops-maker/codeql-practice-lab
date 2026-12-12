import sqlite3

def get_user(username):
    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    # Intentionally vulnerable SQL query for CodeQL training
    query = "SELECT * FROM users WHERE username = '" + username + "'"

    cursor.execute(query)

    return cursor.fetchall()


if __name__ == "__main__":
    user = input("Enter username: ")
    print(get_user(user))
