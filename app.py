
from flask import Flask, jsonify, render_template
from database import create_database
import sqlite3

app = Flask(__name__)

# Connect to our coffee database
def get_db():
    connection = sqlite3.connect("coffee.db")
    connection.row_factory = sqlite3.Row
    return connection


# Show the coffee website
@app.route("/")
def home():
    return render_template("index.html")


# Get all coffees and their votes
@app.route("/items")
def get_items():
    connection = get_db()

    items = connection.execute(
        "SELECT * FROM items ORDER BY votes DESC"
    ).fetchall()

    connection.close()

    return jsonify([dict(item) for item in items])


# Add one vote to a coffee
@app.route("/items/<int:item_id>/vote", methods=["POST"])
def vote(item_id):
    connection = get_db()

    cursor = connection.execute(
        "UPDATE items SET votes = votes + 1 WHERE id = ?",
        (item_id,)
    )

    if cursor.rowcount == 0:
        connection.close()
        return jsonify({"error": "Coffee not found"}), 404

    connection.commit()

    item = connection.execute(
        "SELECT * FROM items WHERE id = ?",
        (item_id,)
    ).fetchone()

    connection.close()

    return jsonify(dict(item))


if __name__ == "__main__":
    create_database()
    app.run(debug=True)
