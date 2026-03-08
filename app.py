from flask import Flask, request
import sqlite3
import os

app = Flask(__name__)

@app.route("/")
def home():
    return open("index.html").read()

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form["name"]
    email = request.form["email"]
    message = request.form["message"]

    conn = sqlite3.connect("messages.db")
    cur = conn.cursor()

    cur.execute("CREATE TABLE IF NOT EXISTS contacts(name TEXT,email TEXT,message TEXT)")
    cur.execute("INSERT INTO contacts VALUES(?,?,?)",(name,email,message))

    conn.commit()
    conn.close()

    return "Message Saved!"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)