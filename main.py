import pymysql
import os
from flask import Flask, session, render_template, redirect, request

conn=pymysql.connect(host="localhost", user="root", password="Satwika@2004", db="online_crime")
cursor=conn.cursor()
app=Flask(__name__)

app.secret_key="online_crime"
admin_username="admin"
admin_password="admin"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/admin_login")
def admin_login():
    return render_template("admin_login.html")

@app.route("/admin_login_action", methods=['post'])
def admin_login_action():
    username = request.form.get('username')
    password = request.form.get('password')
    if username == admin_username and password == admin_password:
        session['role'] = "admin"
        return redirect("/admin_home")
    else:
        return render_template("message.html", message='Invalid Login Details')


@app.route("/admin_home")
def admin_home():
    session['role']="admin"
    return render_template("admin_home.html")

@app.route("/residents_login")
def residents_login():
    return render_template("residents_login.html")

@app.route("/residents_registration")
def resident_registration():
    return render_template("residents_registration.html")

@app.route("/residents_registration_action",methods=['post'])
def residents_registration():
    first_name=request.form.get("first_name")
    last_name=request.form.get("last_name")
    email = request.form.get("email")
    phone = request.form.get("phone")
    dob = request.form.get("dob")
    gender = request.form.get("gender")
    gov_id = request.form.get("gov_id")
    house_no = request.form.get("house_no")
    street = request.form.get("street")
    neighbourhood = request.form.get("neighbourhood")
    state = request.form.get("state")
    zipcode = request.form.get("zipcode")

    count = cursor.execute("select * from residents where email ='" + str(email) + "' ")
    if count > 0:
        return render_template("message.html", message='Email already registered')
    count = cursor.execute("select * from residents where phone ='" + str(phone) + "' ")
    if count > 0:
        return render_template("message.html", message='Number already registered')
    cursor.execute("insert into residents(name, email, phone, password,is_producer,address) values ('" + str(first_name) + "','" + str(last_name) + "','" + str(email) + "','" + str(phone) + "','" + str(dob) + "','" + str(gender) + "','"+str(gov_id)+"','"+str(house_no)+"','"+str(street)+"','"+str(neighbourhood)+"','"+str(state)+"','"+str(zipcode)+"')")
    conn.commit()
    return render_template("message.html", message='Resident Added Successfully')

@app.route("/residents_login_action", methods=['post'])
def residents_login_action():
    email = request.form.get('email')
    password = request.form.get('password')
    count = cursor.execute("select * from residents where email ='"+str(email)+"' and password = '"+str(password)+"'  ")
    if count > 0:
        residents = cursor.fetchall()
        resident_id = residents[0][0]
        session['role'] = "resident"
        session['resident_id'] = resident_id
        return redirect("/resident_home")
    else:
        return render_template("message.html", message='Invalid Login Details')

@app.route("/residents_home")
def resident_home():
    session['role']="residents"
    return render_template("residents_home.html")






















app.run(debug=True)