import json
import os
from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

MONGO_URI = os.getenv("MONGO_URI")


# task 1 - /api route, reads data from data.json and sends it as json
@app.route("/api")
def api():
    with open("data.json") as f:
        data = json.load(f)
    return jsonify(data)


# task 2 - form page, saves the data in mongodb atlas
@app.route("/", methods=["GET", "POST"])
def form():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if name == "" or email == "" or message == "":
            return render_template("form.html", error="All fields are required")

        try:
            client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
            db = client["flask_db"]
            db["submissions"].insert_one({
                "name": name,
                "email": email,
                "message": message
            })
        except Exception as e:
            # show the error on the same page, no redirect
            return render_template("form.html", error=str(e))

        return redirect(url_for("success"))

    return render_template("form.html")


@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(debug=True)
