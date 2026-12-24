import sqlite3
from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)
db = sqlite3.connect("msg.db", check_same_thread=False)
db.execute("CREATE TABLE IF NOT EXISTS msg(text TEXT)")

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        db.execute("INSERT INTO msg VALUES (?)", (request.form["text"],))
        db.commit()
    items = "".join(f"<li>{escape(r[0])}</li>" for r in db.execute("SELECT text FROM msg"))
    return f"<form method='post'><input name='text'><button>Post</button></form><ul>{items}</ul>"

app.run()