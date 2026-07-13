from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "mysecretkey"

# Temporary user storage
users = {}

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/register_user", methods=["POST"])
def register_user():

    username = request.form["username"]
    password = request.form["password"]

    if username in users:
        return "Username already exists!"

    users[username] = password

    return redirect(url_for("home"))

@app.route("/login", methods=["POST"])
def login():

    username = request.form["username"]
    password = request.form["password"]

    if username in users and users[username] == password:

        session["username"] = username
        return redirect(url_for("dashboard"))

    return "Invalid Username or Password"

@app.route("/dashboard")
def dashboard():

    if "username" not in session:
        return redirect(url_for("home"))

    return render_template("dashboard.html",
                           username=session["username"])

@app.route("/logout")
def logout():

    session.pop("username", None)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)