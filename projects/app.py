from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Dummy login details for testing
USER = "admin"
PASS = "1234"

@app.route("/")
def index():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    if username == USER and password == PASS:
        return "Login Successful! Welcome."
    else:
        return "Invalid Username or Password"

if __name__ == "__main__":
    app.run(debug=True)
