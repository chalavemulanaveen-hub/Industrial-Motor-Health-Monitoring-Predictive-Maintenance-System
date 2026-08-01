from flask import Flask, render_template, request, redirect, session
import sqlite3
import random
import datetime
import joblib
import numpy as np

from werkzeug.security import generate_password_hash, check_password_hash


app = Flask(__name__)

app.secret_key = "motor_monitor_secret"


DATABASE = "database/motor.db"



# -------------------------
# Load AI Model
# -------------------------

MODEL = None
ENCODER = None


try:

    MODEL = joblib.load(
        "models/motor_model.pkl"
    )

    ENCODER = joblib.load(
        "models/encoder.pkl"
    )

    print("AI MODEL LOADED SUCCESSFULLY")


except Exception as e:

    print("MODEL LOADING ERROR:", e)




# -------------------------
# Database Creation
# -------------------------

def create_database():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        email TEXT,
        password TEXT

    )
    """)



    cursor.execute("""
    CREATE TABLE IF NOT EXISTS motor_data(

        id INTEGER PRIMARY KEY AUTOINCREMENT,
        voltage REAL,
        current REAL,
        temperature REAL,
        vibration REAL,
        rpm INTEGER,
        power REAL,
        efficiency REAL,
        health TEXT,
        time TEXT

    )
    """)



    conn.commit()

    conn.close()



create_database()




# -------------------------
# Motor Data Simulation
# -------------------------

def generate_motor_data():


    voltage = round(random.uniform(380,420),2)

    current = round(random.uniform(5,25),2)

    temperature = round(random.uniform(40,90),2)

    vibration = round(random.uniform(1,10),2)

    rpm = random.randint(1400,1500)



    power = round(
        (voltage * current * 1.732)/1000,
        2
    )


    efficiency = round(
        random.uniform(80,98),
        2
    )



    if temperature > 80 or vibration > 8:

        health = "MAINTENANCE REQUIRED"


    elif temperature > 65:

        health = "WARNING"


    else:

        health = "HEALTHY"



    time = datetime.datetime.now().strftime("%H:%M:%S")



    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()


    cursor.execute("""
    INSERT INTO motor_data
    (
    voltage,
    current,
    temperature,
    vibration,
    rpm,
    power,
    efficiency,
    health,
    time
    )

    VALUES(?,?,?,?,?,?,?,?,?)

    """,

    (
        voltage,
        current,
        temperature,
        vibration,
        rpm,
        power,
        efficiency,
        health,
        time
    ))


    conn.commit()

    conn.close()




# -------------------------
# Home
# -------------------------

@app.route("/")
def home():

    return redirect("/login")





# -------------------------
# Register
# -------------------------

@app.route("/register", methods=["GET","POST"])
def register():


    if request.method == "POST":


        username = request.form["username"]

        email = request.form["email"]

        password = generate_password_hash(
            request.form["password"]
        )



        conn = sqlite3.connect(DATABASE)

        cursor = conn.cursor()



        cursor.execute("""
        INSERT INTO users
        (username,email,password)

        VALUES(?,?,?)

        """,

        (
            username,
            email,
            password
        ))



        conn.commit()

        conn.close()



        return redirect("/login")



    return render_template("register.html")







# -------------------------
# Login
# -------------------------

@app.route("/login", methods=["GET","POST"])
def login():


    if request.method == "POST":


        email = request.form["email"]

        password = request.form["password"]



        conn = sqlite3.connect(DATABASE)

        cursor = conn.cursor()



        cursor.execute(
        "SELECT * FROM users WHERE email=?",
        (email,)
        )


        user = cursor.fetchone()



        conn.close()



        if user and check_password_hash(
            user[3],
            password
        ):


            session["user"] = user[1]


            return redirect("/dashboard")



    return render_template("login.html")






# -------------------------
# Dashboard
# -------------------------

@app.route("/dashboard")
def dashboard():


    if "user" not in session:

        return redirect("/login")



    generate_motor_data()



    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()



    cursor.execute("""
    SELECT * FROM motor_data
    ORDER BY id DESC
    LIMIT 10
    """)



    data = cursor.fetchall()



    conn.close()



    return render_template(
        "dashboard.html",
        data=data
    )






# -------------------------
# AI Prediction
# -------------------------

@app.route("/prediction", methods=["GET","POST"])
def prediction():


    result = None



    if request.method == "POST":



        voltage = float(request.form["voltage"])

        current = float(request.form["current"])

        temperature = float(request.form["temperature"])

        vibration = float(request.form["vibration"])

        rpm = float(request.form["rpm"])

        power = float(request.form["power"])

        efficiency = float(request.form["efficiency"])




        input_data = [[

            voltage,
            current,
            temperature,
            vibration,
            rpm,
            power,
            efficiency

        ]]



        prediction_value = MODEL.predict(
            input_data
        )



        result = ENCODER.inverse_transform(
            prediction_value
        )[0]



    return render_template(
        "prediction.html",
        result=result
    )







# -------------------------
# Logout
# -------------------------

@app.route("/logout")
def logout():

    session.pop("user",None)

    return redirect("/login")






# -------------------------
# Run Application
# -------------------------

if __name__ == "__main__":

    app.run(debug=True)