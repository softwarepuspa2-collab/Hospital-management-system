from flask import Flask, request, redirect, render_template
import mysql.connector
import time

app = Flask(__name__)


def connect_db():

    while True:

        try:

            conn = mysql.connector.connect(

                host="mysql",

                user="root",

                password="root123",

                database="hospital"

            )

            return conn

        except:

            print("Waiting for MySQL...")

            time.sleep(2)


@app.route("/")
def home():

    conn = connect_db()

    cursor = conn.cursor()

    search = request.args.get("search")

    if search:

        cursor.execute(

            "SELECT * FROM patients WHERE name LIKE %s",

            ("%" + search + "%",)

        )

    else:

        cursor.execute(

            "SELECT * FROM patients"

        )

    patients = cursor.fetchall()

    cursor.close()

    conn.close()

    return render_template(

        "index.html",

        patients=patients

    )


@app.route("/add", methods=["POST"])
def add_patient():

    name = request.form["name"]

    age = request.form["age"]

    disease = request.form["disease"]

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute(

        "INSERT INTO patients(name,age,disease) VALUES(%s,%s,%s)",

        (name, age, disease)

    )

    conn.commit()

    cursor.close()

    conn.close()

    return redirect("/")


@app.route("/delete/<int:id>")
def delete_patient(id):

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute(

        "DELETE FROM patients WHERE id=%s",

        (id,)

    )

    conn.commit()

    cursor.close()

    conn.close()

    return redirect("/")


@app.route("/edit/<int:id>")
def edit_patient(id):

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute(

        "SELECT * FROM patients WHERE id=%s",

        (id,)

    )

    patient = cursor.fetchone()

    cursor.close()

    conn.close()

    return render_template(

        "edit.html",

        patient=patient

    )


@app.route("/update/<int:id>", methods=["POST"])
def update_patient(id):

    name = request.form["name"]

    age = request.form["age"]

    disease = request.form["disease"]

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute(

        """

        UPDATE patients

        SET

        name=%s,

        age=%s,

        disease=%s

        WHERE id=%s

        """,

        (name, age, disease, id)

    )

    conn.commit()

    cursor.close()

    conn.close()

    return redirect("/")


if __name__ == "__main__":

    app.run(

        host="0.0.0.0",

        port=5000

    )
