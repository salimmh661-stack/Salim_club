
from flask import Flask, render_template, request
import sqlite3, os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "uploads"

def get_db():
    return sqlite3.connect("database.db")

@app.route("/", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        data = request.form
        file = request.files["certificate"]
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

        db = get_db()
        db.execute(
            "INSERT INTO members (first_name, last_name, email, major, certificate) VALUES (?,?,?,?,?)",
            (data["first_name"], data["last_name"], data["email"], data["major"], filename)
        )
        db.commit()
        db.close()
        return render_template("success.html")
    return render_template("register.html")

@app.route("/admin")
def admin():
    db = get_db()
    members = db.execute("SELECT * FROM members").fetchall()
    db.close()
    return render_template("admin.html", members=members)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
