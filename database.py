
import sqlite3


def create_database():
    connection = sqlite3.connect("coffee.db")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            votes INTEGER NOT NULL DEFAULT 0
        )
    """)

    coffees = [
        "Espresso",
        "Cappuccino",
        "Latte",
        "Americano",
        "Mocha"
    ]

    for coffee in coffees:
        connection.execute(
            "INSERT OR IGNORE INTO items (name, votes) VALUES (?, 0)",
            (coffee,)
        )

    connection.commit()
    connection.close()

    print("Coffee database created successfully!")


if __name__ == "__main__":
    create_database()
