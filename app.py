from flask import Flask, render_template, request, redirect
import json
import pandas as pd
import subprocess

import capture
import train


app = Flask(__name__)


# HOME PAGE
@app.route('/')
def home():

    return render_template(
        "index.html"
    )


# REGISTER PAGE
@app.route('/register')
def register():

    return render_template(
        "register.html"
    )


# LOGIN PAGE
@app.route('/login')
def login():

    return render_template(
        "login.html"
    )


# SAVE FACULTY
@app.route(
    '/save_faculty',
    methods=['POST']
)
def save_faculty():

    data = {

        "username":
        request.form['username'],

        "password":
        request.form['password']

    }


    with open(
        "faculty.json",
        "w"
    ) as f:

        json.dump(
            data,
            f
        )


    return redirect('/')


# LOGIN CHECK
@app.route(
    '/check_login',
    methods=['POST']
)
def check_login():

    with open(
        "faculty.json"
    ) as f:

        data = json.load(
            f
        )


    if (

        request.form['username']

        ==

        data["username"]

        and

        request.form['password']

        ==

        data["password"]

    ):

        return render_template(
            "dashboard.html"
        )


    return "Invalid Login"


# DASHBOARD
@app.route('/dashboard')
def dashboard():

    return render_template(
        "dashboard.html"
    )


# REGISTER STUDENT
@app.route('/add_student')
def add_student():

    capture.capture_faces()


    train.train_model()


    return redirect(
        '/dashboard'
    )


# MARK ATTENDANCE
@app.route('/mark_attendance')
def mark_attendance():

    print(
        "Opening attendance camera..."
    )


    # WINDOWS: hide console
    subprocess.Popen(

        ["python", "recognize.py"],

        creationflags=
        subprocess.CREATE_NO_WINDOW

    )


    return redirect(
        '/dashboard'
    )


# VIEW ATTENDANCE
@app.route('/attendance_sheet')
def attendance_sheet():

    rows = []


    try:

        df = pd.read_csv(
            "attendance.csv"
        )

        rows = df.values.tolist()

    except:
        pass


    return render_template(

        "attendance.html",

        rows=rows

    )


if __name__ == "__main__":

    app.run(
        debug=False,
        use_reloader=False
    )