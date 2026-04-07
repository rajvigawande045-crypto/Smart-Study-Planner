from flask import Flask, render_template, redirect, url_for, request

app = Flask(__name__)

# Home / Landing Page
@app.route("/")
def index():
    return render_template("index.html")


# Login Page
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # You can add authentication logic here
        return redirect(url_for("plan"))
    return render_template("login.html")


# Logout
@app.route("/logout")
def logout():
    return redirect(url_for("index"))


# Study Plan Page
@app.route("/plan")
def plan():
    return render_template("plan.html")


# Study Progress Page
@app.route("/progress")
def progress():
    return render_template("progress.html")


# Study Hours Page
@app.route("/studyhours")
def studyhours():
    return render_template("studyhours.html")


# Subjects Page
@app.route("/subjects")
def subjects():
    return render_template("subjects.html")


# Goals Page
@app.route("/goal")
def goal():
    return render_template("goal.html")


# Settings Page
@app.route("/settings")
def settings():
    return render_template("settings.html")


# Study Plan Detailed Page
@app.route("/studyplan")
def studyplan():
    return render_template("studyplan.html")


# Run App
if __name__ == "__main__":
    app.run(debug=True)