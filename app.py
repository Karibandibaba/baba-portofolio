from flask import Flask, render_template, request, flash, redirect, url_for
from pathlib import Path
import sqlite3
import re

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "messages.db"

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-to-a-long-random-secret-before-deployment"
app.config["MAX_CONTENT_LENGTH"] = 1 * 1024 * 1024


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_db_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                subject TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        connection.commit()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/contact", methods=["POST"])
def contact():
    # A hidden field helps filter basic bot submissions.
    if request.form.get("website", "").strip():
        flash("Thanks! Your message has been received.", "success")
        return redirect(url_for("home") + "#contact")

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    subject = request.form.get("subject", "").strip()
    message = request.form.get("message", "").strip()

    if not all([name, email, subject, message]):
        flash("Please complete all fields before sending.", "error")
        return redirect(url_for("home") + "#contact")

    if len(name) > 80 or len(email) > 120 or len(subject) > 120 or len(message) > 3000:
        flash("One or more fields are too long. Please shorten your message.", "error")
        return redirect(url_for("home") + "#contact")

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        flash("Please enter a valid email address.", "error")
        return redirect(url_for("home") + "#contact")

    with get_db_connection() as connection:
        connection.execute(
            "INSERT INTO messages (name, email, subject, message) VALUES (?, ?, ?, ?)",
            (name, email, subject, message),
        )
        connection.commit()

    flash("Thank you! Your message has been sent successfully.", "success")
    return redirect(url_for("home") + "#contact")


@app.errorhandler(413)
def request_too_large(_error):
    flash("Your submission is too large. Please shorten it and try again.", "error")
    return redirect(url_for("home") + "#contact")


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
