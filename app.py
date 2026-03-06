from flask import Flask, render_template, request, redirect, flash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "secret123"

# Create database and table if it doesn't exist
def init_db():
    conn = sqlite3.connect("database.db")
    conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()

init_db()  # Run this when app starts

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]

        conn = sqlite3.connect("database.db")
        conn.execute("INSERT INTO users (name) VALUES (?)", (name,))
        conn.commit()
        conn.close()

        flash("User added successfully!")
        return redirect("/users")

    return render_template("index.html")


@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]

    conn = sqlite3.connect("database.db")
    conn.execute("INSERT INTO users (name) VALUES (?)", (name,))
    conn.commit()
    conn.close()

    flash("User added successfully!")
    return redirect("/users")


@app.route("/users")
def users():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM users")
    users = cur.fetchall()

    conn.close()

    return render_template("users.html", users=users)


@app.route("/delete/<int:id>")
def delete(id):
    conn = sqlite3.connect("database.db")
    conn.execute("DELETE FROM users WHERE id=?", (id,))
    conn.commit()
    conn.close()

    flash("User deleted successfully!")
    return redirect("/users")


@app.route("/edit/<int:id>")
def edit(id):
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM users WHERE id=?", (id,))
    user = cur.fetchone()

    conn.close()

    return render_template("edit.html", user=user)


@app.route("/update/<int:id>", methods=["POST"])
def update(id):
    name = request.form["name"]

    conn = sqlite3.connect("database.db")
    conn.execute("UPDATE users SET name=? WHERE id=?", (name, id))
    conn.commit()
    conn.close()

    flash("User updated successfully!")
    return redirect("/users")


if __name__ == "__main__":
    app.run(debug=True)