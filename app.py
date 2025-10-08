from flask import Flask, render_template, redirect, send_file, url_for, request, session, flash, send_from_directory, jsonify, make_response
import jinja2
from flask_mail import Mail, Message
import mysql.connector
from flask_sqlalchemy import SQLAlchemy
from flask_mysqldb import MySQL
from werkzeug.utils import secure_filename
from passlib.hash import sha256_crypt
from password_strength import PasswordPolicy
import pdfkit
import re
import os
import json
from flask_cors import CORS

# Email Verification and otp generation 
# from twilio.rest import Client
# from sendgrid import SendGridAPIClient
# from sendgrid.helpers.mail import Mail

from forms import (
    LoginForm,
    SignUpForm,
    ForgetForm,
    ResetPasswordForm,
    employeeloginForm,
    caruploadform,
    adminform,
    mastercreationform,
    masterform,
)

app = Flask(__name__)
CORS(app)

# Mail Configurations
app.config["MAIL_SERVER"] = "smtp.gmail.com"
app.config["MAIL_PORT"] = 465
app.config["MAIL_USERNAME"] = "clobus400@gmail.com"
app.config["MAIL_PASSWORD"] = "Clobus@1b"
app.config["MAIL_USE_TLS"] = False
app.config["MAIL_USE_SSL"] = True
mail = Mail(app)


app.app_context().push()

app.config["SQLALCHEMY_DATABASE_URI"] = "mysql://root:@localhost/mr_motor"
app.config["SQLALCHEMY_TRACK_MODIFICATION"] = False
app.config["SECRET_KEY"] = "dfewfew123213rwdsgert34tgfd1234trgf"
UPLOAD_FOLDER = "Static/Images/uploads"
ALLOWED_EXTENSIONS = {"txt", "pdf", "png", "jpg", "jpeg", "gif"}

db = SQLAlchemy(app)

conn = mysql.connector.connect(
    host="localhost", database="mr_motor", user="root", password="root"
)

# class Admin(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(250))
#     password = db.Column(db.String(250))
#     email = db.Column(db.String(250))


Onlinecheck = {
    "user_online": False,
    "employee_online": False,
    "admin_online": False,
    "master_online": False,
}

admindetails = {}

# Configuration for js/jsx files to run
@app.route('/static/<path:path>')
def send_static(path):
    response = send_from_directory('static', path)
    response.headers['Content-Type'] = 'application/javascript'
    return response

@app.route('/productrsx')
def productrsx():
    return render_template('productspage.html')

@app.route("/home")
@app.route("/")
def home():
    featuredCars = featuredcars()
    return render_template("index.html", featuredcars = featuredCars)

def featuredcars():
    curs = conn.cursor(buffered=True)
    curs.execute("SELECT * FROM `car_details` ORDER BY ID DESC LIMIT 5;")
    featurecars = curs.fetchall()
    return featurecars

@app.route("/adlogin", methods=["GET", "POST"])
def adminlogin():
    global admindetails
    if Onlinecheck["user_online"] == True or Onlinecheck["employee_online"] == True:
        return redirect(url_for("home"))
    else:
        if request.method == "POST":  
            adminid = request.form["email"]
            password = request.form["password"]
            curs = conn.cursor()
            curs.execute(
                "Select * from `admin` where admin_email = %s",
                [adminid],
            )
            res = curs.fetchone()
            if res:
                if res[3] == password:
                    print(res)
                    session["admin"] = res[2]
                    Onlinecheck["admin_online"] = True
                    session["adminid"] = res[0]
                    print(admindetails)
                    return redirect(url_for("admindashboard"))
                else:
                    return render_template("admin.html", message="Invalid Credentials")
            else:
                return render_template("admin.html", message="Not Admin Instance found")
        return render_template("admin.html")

@app.route("/adminlogout")
def adminlog():
    session.pop("admin", None)
    return redirect(url_for("userlogin", _scheme="http", _external=True))


@app.route("/admindashboard")
def admindashboard():
    if "admin" in session:
        curs = conn.cursor()
        curs.execute("SELECT * from `admin` Where admin_email = %s", [session["admin"]])
        admindetails = curs.fetchall()
        print(admindetails)
        return render_template("admindashboard.html", admindetails=admindetails)
    else:
        return redirect(url_for("adminlogin"))

@app.route("/breach")
def breach():
    return redirect(url_for("/home"))
    # return render_template("breach.html", Onlinecheck=Onlinecheck)


@app.route("/master", methods=["GET", "POST"])
def master():
    form = masterform()
    if (
        Onlinecheck["user_online"] == True
        or Onlinecheck["employee_online"] == True
        or Onlinecheck["admin_online"] == True
    ):
        return redirect(url_for("breach"))
    if Onlinecheck["master_online"] == True:
        return redirect(url_for("masterdashboard"))
    if form.validate_on_submit():
        masterkey = form.masterkey.data
        password = form.password.data
        curs = conn.cursor(buffered=True)
        curs.execute("SELECT * FROM `master`")
        admin = curs.fetchone()
        if sha256_crypt.verify(masterkey, admin[0]) and sha256_crypt.verify(
            password, admin[2]
        ):
            session["master"] = admin[0]
            Onlinecheck["master_online"] = True
            return redirect(url_for("masterdashboard"))
        else:
            return render_template(
                "masterlogin.html", form=form, message="invalid Credentials"
            )
    return render_template("masterlogin.html", form=form)


@app.route("/masterdashboard")
def masterdashboard():
    curs = conn.cursor(buffered=True)
    curs.execute("SELECT * FROM master")
    master = curs.fetchone()
    if Onlinecheck["user_online"] == True or Onlinecheck["employee_online"] == True:
        return redirect(url_for("breach"))
    if sha256_crypt.verify(session["admin"], master[3]):
        if "master" in session:
            return render_template("masterdashboard.html", master=master)
        else:
            return redirect(url_for("master"))


@app.route("/masterlogout")
def masterlogout():
    session.pop("master", None)
    Onlinecheck["master_online"] = False
    return redirect(url_for("master", _scheme="http", _external=True))


@app.route("/login", methods=["GET", "POST"])
def userlogin():
    form = LoginForm()
    if form.validate_on_submit():
        useremail = form.email.data
        password = form.password.data
        curs = conn.cursor(buffered=True)
        curs.execute("Select * from userdetails where user_email = %s", [useremail])
        res = curs.fetchone()
        print(res)
        if res:
            passwordverification = sha256_crypt.verify(password, res[3])
            if passwordverification:
                session["username"] = res[1]
                session["userid"] = res[0]
                Onlinecheck["user_online"] = True
                # universal = session['username']
                print(Onlinecheck)
                return redirect(url_for("home"))
            else:
                message = "Incorrect Password"
                return render_template("login.html", form=form, message=message)
        else:
            return render_template('login.html', form=form, message='No Account Found')
    return render_template("login.html", form=form)


@app.route("/logout")
def logout():
    Onlinecheck["user_online"] = False
    session.pop("username", None)
    session.pop("password", None)
    return redirect(url_for("userlogin", _scheme="http", _external=True))


@app.route("/signup", methods=["GET", "POST"])
@app.route("/register", methods=["GET", "POST"])
def newuser():
    # for validation
    form = SignUpForm()
    if form.validate_on_submit():
        cur = conn.cursor()
        email = form.email.data
        cur.execute("Select user_email from userdetails Where user_email = %s", [email])
        availability = cur.fetchall()
        print(availability)
        #  Checks if there is a user with the same email
        if availability == []:
            fullname = form.fullname.data
            password = sha256_crypt.hash(form.password.data)
            hint = request.form["hint"]
            hinttype = request.form["hint_type"]
            cur.execute("SELECT MAX(id) FROM userdetails")
            ids = cur.fetchone()
            idcount = 1 if ids is None else ids[0] + 1 if ids[0] is not None else 1
            print(idcount)
            # Checks if the hint and hint type are filled
            if hint == "" or hinttype == "default":
                return render_template(
                    "register.html",
                    hintmessage="Please fill in the hint and hint type",
                    form=form,
                )

            cur.execute(
                "INSERT INTO userdetails(id, username, user_email, password, hint, hint_type) VALUES (%s, %s, %s, %s, %s, %s)",
                (idcount, fullname, email, password, hint, hinttype),
            )
            conn.commit()
            cur.close()
            print("Posted to Database")
            return redirect(url_for("userlogin"))
        # If there is a user with the same email
        else:
            form.email.data = ""
            form.fullname.data = ""
            form.password.data = ""
            form.confirm.data = ""
            request.hint_type = "default"
            request.hint = ""
            return render_template(
                "register.html", message="Email already exists", form=form
            )
    elif form.errors:
        print(form.errors.items())
        print(form.email.errors)
        print(form.password.errors)
        if form.email.errors and form.password.errors:
            return render_template(
                "register.html",
                emailerror="Invalid Email",
                passworderror="Password Must Match",
                form=form,
            )
        elif form.email.errors:
            return render_template(
                "register.html",
                emailerror="Invalid Email",
                passworderror=False,
                form=form,
            )
        else:
            message = "Password must Match"
            return render_template(
                "register.html",
                emailerror=False,
                passworderror="Password Match",
                form=form,
            )
    return render_template("register.html", message=False, form=form)


forgetuser = {}


@app.route("/forget", methods=["GET", "POST"])
def forget():
    form = ForgetForm()
    if form.validate_on_submit():
        print("validated")
        useremail = form.email.data
        curs = conn.cursor(buffered=True)
        curs.execute(
            "Select user_email from userdetails where user_email = %s", [useremail]
        )
        res = curs.fetchone()
        if res:
            forgetuser["username"] = res[0]
            return redirect(url_for("hintchecker"))
        else:
            return render_template(
                "forget.html", message="Email does not exist", form=form
            )
    return render_template("forget.html", form=form)


# hint checker
count = 0


@app.route("/hintchecker", methods=["GET", "POST"])
def hintchecker():
    global count
    if "username" in forgetuser:
        username = forgetuser["username"]
        curs = conn.cursor(buffered=True)
        curs.execute(
        "Select hint, hint_type from userdetails where user_email = %s", [username]
        )
        hint = curs.fetchone()
        if request.method == "POST":
            hintanswer = request.form["hintanswer"]
            capanswer = hint[0].capitalize()
            if hintanswer == hint[0] or hintanswer == capanswer:
                return redirect(url_for("resetpassword"))
            else:
                count += 1
                print(count)
                if count == 3:
                    return render_template(
                    "hintchecker.html",
                    hint=hint,
                    message="You have exceeded the number of attempts Create a new account",
                )
            # return render_template('hintchecker.html', hint=hint, message="Incorrect Hint")
    else:
        return redirect('forget')
    return render_template("hintchecker.html", hint=hint)


@app.route("/resetpassword", methods=["GET", "POST"])
def resetpassword():
    form = ResetPasswordForm()
    if "username" in forgetuser:
        if form.validate_on_submit():
            password = sha256_crypt.hash(form.password.data)
            curs = conn.cursor(buffered=True)
            curs.execute('SELECT password from userdetails Where password = %s', [password])
            match = curs.fetchone()
            if match:
                return render_template('resetpassword.html', errormessage = "Error: The new password you entered is the same as your old password. Please choose a different password.")
            else:
                curs.execute(
                    "Update userdetails set password = %s where user_email = %s",
                    [password, forgetuser["username"]],
                )
                conn.commit()
                return redirect(url_for('userlogin'))
        elif form.errors:
            form.errors.items()
            if form.password.errors:
                return render_template(
                    "resetpassword.html", errormessage="Password Must Match", form=form
                )
    else:
        return redirect(url_for('forget'))
    return render_template("resetpassword.html", form=form)


@app.route("/<anynomus>")
def urlnotfound(anynomus):
    return render_template("404.html")


@app.route("/emplog", methods=["GET", "POST"])
@app.route("/employee", methods=["GET", "POST"])
def employee():
    form = employeeloginForm()
    if Onlinecheck["user_online"] == True:
        return redirect(url_for("home"))
    elif Onlinecheck['employee_online'] == True:
        return redirect(url_for('empdashboard'))
    else:
        if form.validate_on_submit():
            empid = form.empid.data
            password = form.password.data
            curs = conn.cursor()
            curs.execute(
                "Select emp_email from employee Where emp_id = %s and password = %s",
                [empid, password],
            )
            emplog = curs.fetchone()
            if emplog:
                session["empid"] = empid
                Onlinecheck["employee_online"] == True
                return redirect(url_for("employeedashboard"))
            else:
                return render_template(
                    "employee.html", form=form, message="No Employee Record Found"
                )
    return render_template("employee.html", form=form)


# workidcount = 0


@app.route("/employeedashboard", methods=["GET", "POST"])
def employeedashboard():
    if "empid" in session:
        curs = conn.cursor()
        curs.execute("Select * from employee where emp_id = %s", [session["empid"]])
        res = curs.fetchone()
        curs.execute(
            "Select * from work_allotment where employee_id = %s", [session["empid"]]
        )
        workalloted = curs.fetchall()
        print(workalloted)
        if request.method == "POST":
            buttonvalue = request.form["checkbox1"]
            taskid = int(request.form["task"])
            testride_value = request.form.get("testride", "0")
            # Handle case where testride might be a date or empty
            try:
                testrideid = int(testride_value) if testride_value and testride_value.isdigit() else 0
            except (ValueError, AttributeError):
                testrideid = 0
            print(buttonvalue, taskid)
            if buttonvalue == "True":
                if testrideid:
                    curs.execute('Select * from booktestrides where id = %s', [testrideid])
                    testridedetails = curs.fetchone()
                    curs.execute('Select MAX(id) from usertestdrives')
                    oldid = curs.fetchone()
                    if oldid[0]:
                        newid = oldid[0] + 1
                    else:
                        newid = 130001
                    curs.execute("INSERT INTO `usertestdrives` ( `id`, `car_id`, `user_id`, `doorNo`, `street`, `locality`, `city`, `state`, `driverLicence`, `bookingdate`, `testridedate`, `testride_id`, `drivers license image path with name`) VALUES ( %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s );", [newid, testridedetails[1],testridedetails[3],testridedetails[4], testridedetails[5],testridedetails[6], testridedetails[7],testridedetails[8], testridedetails[9], testridedetails[10], testridedetails[11], testridedetails[0], testridedetails[12]])
                    curs.execute(
                    "Update work_allotment SET `status` = FALSE Where work_id = %s;", [taskid])
                    curs.execute("Update booktestrides SET `status` = FALSE Where id = %s;", [testrideid])
                else:
                    curs.execute(
                    "Update work_allotment SET `status` = FALSE Where work_id = %s;", [taskid])
                conn.commit()
                curs.close()
                return redirect(url_for("employeedashboard"))
            elif buttonvalue == "False":
                if testrideid:
                    curs.execute('Select * from booktestrides where id = %s', [testrideid])
                    testridedetails = curs.fetchone()
                    curs.execute(
                        "Update work_allotment SET `status` = TRUE Where work_id = %s;",
                        [taskid],
                    )
                    curs.execute("Update booktestrides SET `status` = True Where id = %s;",[testrideid])
                    curs.execute("Delete from `usertestdrives` Where testride_id = %s;", [testrideid])
                else:
                    curs.execute(
                        "Update work_allotment SET `status` = TRUE Where work_id = %s;",
                        [taskid],
                    )
                conn.commit()
                curs.close()
                return redirect(url_for("employeedashboard"))
        return render_template(
            "employeedashboard.html", res=res, workalloted=workalloted
        )
    return render_template("employeedashboard.html")


@app.route("/examplelist")
def examplelist():
    curs = conn.cursor(buffered=True)
    curs.execute("select * from userdetails")
    userdetails = curs.fetchall()
    return render_template("examplelist.html", userdetails=userdetails)


def generatespecificationid(carname, brandname, modelyear):
    carkey = carname[0:3]
    yearkey = modelyear[0:4]
    curs = conn.cursor(buffered=True)
    curs.execute("SELECT * from brand where id = %s", [brandname])
    brandid = curs.fetchone()
    print(brandname)
    brandkey = brandname[0:3]
    specid = carkey + yearkey + brandkey
    return specid


def engineidgenerator(enginemodel, specificationdetails):
    engineid = specificationdetails + enginemodel
    return engineid


def generateinsuranceid(insurancetype, carname, carid):
    insuranceid = insurancetype + carid + carname
    return insuranceid

def generatecarid(carname, brand, modelyear):
    carid = carname + brand + modelyear
    return carid

def caridgenerator(carname, brand, modelyear, color, timestamp):
    carid = brand[0:3] + carname + modelyear + color[0:3] + timestamp
    return carid
    
def carfoldercreation(brandname, carname, modelyear, timestamp):
    mainpath = "Static/Images/uploads/" + brandname + "/"
    foldername = carname + modelyear + timestamp
    folder = mainpath + foldername
    if os.path.exists(folder):
        return 0
    else: 
        os.makedirs(folder)
        return foldername

@app.route("/caruploading", methods=["GET", "POST"])
def caruploading():
    adminid = session["adminid"]
    curs = conn.cursor()
    curs.execute("SELECT * FROM `admin` WHERE id = %s", [adminid])
    admindetails = curs.fetchall()
    curs.execute("SELECT * FROM `brand`")
    brands = curs.fetchall()
    form = caruploadform()
    if request.method == "POST":
        # Basic Details
        images = request.files.getlist('Cars')
        brandname = request.form["brandname"]
        car = request.form["carname"]
        carname = car.strip()
        timestamp = request.form["timestamp"]
        curs = conn.cursor()
        # SPECIFICATION DETAILS
        color = request.form["color"]
        cartype = request.form["cartype"]
        fuelcapacity = request.form["tank_capacity"]
        price = request.form["price"]
        modelyear = request.form["modelyear"]
        kmdriven = request.form['kmDriven']
        Seats = request.form['seats']
        Drive_type = request.form['drive_type']
        Doors = request.form['doors']
        
        # brandid = brand[0] + 1

        # ENGINE DETAILS
        cubicCapacity = request.form["cc"]
        cylinders = request.form["cylinders"]
        engineModel = request.form["engine-model"]
        fuel = request.form["fuel"]
        mileage = request.form["mileage"]
        transmission = request.form["transmission"]

        # Registration Details
        registration = request.form['registration']
        registrationyear = request.form['registrationyear']
        # filename = file.filename
        # extension = filename.rsplit(".", 1)[1].lower()
        folder = carfoldercreation(brandname, carname, modelyear, timestamp)
        print(folder)
        if folder == 0:
            print(folder)
            return render_template('Caruploading.html', form=form, admindetails=admindetails, brands=brands, message='Car Already Exists')
        else:
            foldername = "Static/Images/uploads/" + brandname + "/" + folder + "/"
            filecount = 0
            extensions = [];
            for file in images:
                filename = file.filename
                extension = filename.rsplit(".", 1)[1].lower()
                filecount += 1
                modefilename = str(filecount) + "." + extension
                # extensions += extension + ','
                extensions.append(extension)
                file.save(foldername + modefilename)
                path = foldername
                print(foldername)            
        # Query to store the car details
            extensionsInJson = json.dumps(extensions)
            curs.execute(
            "INSERT INTO `car_details` ( `id`, `brand`, `imgpath`, `ontestride`, `price`, `cubic_Capacity`, `cylinders_count`, `engine_model`, `fueltype`, `mileage`, `transmission`, `color`, `cartype`, `tank_capacity`, `modelyear`, `Carname`, `imagecount`, `extensions`, `kmdriven`, `seats`, `doors`, `drivetype`, `registerationstate`, `registerationYear`, `userid`, `bymrm`) VALUES ( %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s );",
            [folder, brandname, path, 0, price, cubicCapacity, cylinders, engineModel, fuel, mileage, transmission, color, cartype, fuelcapacity, modelyear, carname, filecount, extensionsInJson, kmdriven, Seats, Doors, Drive_type, registration, registrationyear, 0, 1],
            )
        
        # # Query for Insurance
        #     curs.execute(
        #     "INSERT INTO `insurance` ( `id`, `insurance_company`, `start_date`, `lapse_date`, `premium_amount`, `insurance_status`, `claimed_times`) VALUES ( %s, %s, %s, %s, %s, %s, %s )",
        #     [insuranceid, insuranceCompany, startdate, lapse, premium, 0, claimed])
            conn.commit()
            curs.close()
            return render_template('caruploading.html', form=form, admindetails=admindetails, brands=brands, successmessage='File uploaded successfully')
    return render_template(
        "caruploading.html", form=form, admindetails=admindetails, brands=brands
    )


@app.route("/admindashboard/adminprofileedit", methods=["GET", "POST"])
def adminprofileedit():
    adminid = session["adminid"]
    curs = conn.cursor()
    curs.execute("SELECT * FROM `admin` WHERE id = %s", [adminid])
    admindetails = curs.fetchall()
    if request.method == "POST":
        adminid = request.form["adminid"]
        name = request.form["name"]
        email = request.form["email"]
        curs = conn.cursor()
        curs.execute("Update `admin` SET `admin_name` = %s, `admin_email` = %s where `id` = %s", [name, email, adminid])
        return render_template("adminedit.html", admindetails=admindetails)
    return render_template("adminedit.html", admindetails=admindetails)

@app.route('/foldercreation', methods=['GET', 'POST'])
def foldercreation():
    count = 0
    if request.method == 'POST':
        files = request.files.getlist("Cars")
        for file in files:
            filename = file.filename
            extension = filename.rsplit(".", 1)[1].lower()
            count += 1
            modifilename = str(count) + "." + extension
            file.save("Static/Images/uploads/" + modifilename)
        return render_template('foldercreation.html')
    return render_template('foldercreation.html')

@app.route("/emplogout")
def emplogout():
    session.pop("empid", None)
    Onlinecheck["employee_online"] = False
    return redirect(url_for("employee"))

@app.route("/products", methods=["GET", "POST"])
def products():
    curs = conn.cursor(buffered=True)
    # Show all cars (bymrm = 1 means available, bymrm = 0 means sold)
    # Filter out cars listed by current user if logged in
    if 'userid' in session:
        curs.execute("SELECT * FROM `car_details` WHERE bymrm = 1 AND userid != %s", [session['userid']])
    else:
        curs.execute("SELECT * FROM `car_details` WHERE bymrm = 1")
    cars = curs.fetchall()
    curs.execute("SELECT DISTINCT brand FROM `car_details`")
    brands = curs.fetchall();
    if request.method == "POST":
        brandname = request.form['brand']
        carprice = request.form['price']
        cartypes = request.form['cartype']
        carmodelyear = request.form['modelyear']
        queryElements = [brandname, carprice, cartypes, carmodelyear]
        columns = {
            'brand': "brand = " + "'" + brandname + "'",
            'price': "price <= " + "'" + carprice + "'",
            'cartype': "cartype = " + "'" + cartypes + "'",
            'modelyear': "modelyear = " + "'" + carmodelyear + "'"
        }
        
        # Build filtered query with user exclusion
        # bymrm = 1 means available cars
        base_filter = "bymrm = 1"
        if 'userid' in session:
            base_filter += f" AND userid != {session['userid']}"
        
        query = f"SELECT * from car_details WHERE {base_filter}"
        additional_filters = []
        
        for i in range(len(queryElements)):
            if(queryElements[i] == '' or queryElements[i] == '100000'):
                continue
            else:
                additional_filters.append(columns[list(columns)[i]])
        
        if additional_filters:
            query += " AND " + " AND ".join(additional_filters)
        
        print(query)
        curs.execute(query)
        fetchedcars = curs.fetchall()
        if fetchedcars:
            return render_template('products.html', cars=fetchedcars, brands=brands)
        else:
            return render_template('products.html', message = 'No Result Found', brands=brands)
    return render_template("products.html", cars=cars, brands=brands)


@app.route("/products/<carid>" )
def productdisplay(carid):
    curs = conn.cursor(buffered=True)
    curs.execute("SELECT * FROM car_details where id = %s", [carid])
    cardetails = curs.fetchall()
    curs.execute('SELECT * from booktestrides where car_id = %s', [carid])
    isontestride = curs.fetchone()
    userid = cardetails[0][24];
    if userid:
        curs.execute('SELECT * from userdetails where id = %s', [userid])
        userdetails = curs.fetchall()
        username = userdetails[0][1]
    else:
        username='Mr.Motor'
    return render_template("cardetails.html", cardetails=cardetails, message=isontestride, uploader=username)


@app.route('/about')
def about():
    return render_template('about.html')

@app.route("/workallotment", methods=["GET", 'POST'])
def workallotment():
    adminid = session["adminid"]
    curs = conn.cursor(buffered=True)
    curs.execute("SELECT * FROM `admin` WHERE id = %s", [adminid])
    admindetails = curs.fetchall()
    curs.execute("SELECT * from `employee`")
    employee = curs.fetchall()
    curs.execute("SELECT * from booktestrides")
    testride = curs.fetchall()
    curs.execute("SELECT MAX(work_id) from work_allotment")
    work = curs.fetchone()
    curs.execute("SELECT * from work_allotment")
    availableTestrides = curs.fetchall()
    if request.method == "POST":
        workid = 1 if work is None else work[0] + 1 if work[0] is not None else 1
        employeeid = request.form["employee"]
        date = request.form["Date"]
        workname = request.form["taskselect"]
        workdescription = request.form['description']
        if request.form['testride'] != 'default':
            testrideid = request.form['testride']
            curs.execute("INSERT INTO `work_allotment` ( `work_id`, `work_name`, `employee_id`, `work_discription`, `status`, `Testride`, `testride_id`, `allotment_date`) VALUES ( %s, %s, %s, %s, %s, %s, %s, %s )", [workid, workname, employeeid, workdescription, 1,  0, testrideid, date]) 
        else:
            curs.execute("INSERT INTO `work_allotment` ( `work_id`, `work_name`, `employee_id`, `work_discription`, `status`, `Testride`, `testride_id`, `allotment_date`) VALUES ( %s, %s, %s, %s, %s, %s, %s, %s )", [workid, workname, employeeid, workdescription, 1,  0, 0, date]) 
        conn.commit()
        curs.close()
        return redirect(url_for('workallotment'))
    return render_template(
        "workallotment.html",
        admindetails=admindetails,
        employee=employee,
        testride=testride,
        work=availableTestrides
    )


@app.route('/deleteworkrecord/<workid>')
def deleteworkrectors(workid):
    workid = workid
    curs = conn.cursor(buffered=True)
    curs.execute('SELECT * FROM `work_allotment` WHERE `work_id` = %s', [workid])
    workdetails = curs.fetchone()
    # workdetails[6] is testride_id (INT), workdetails[7] is allotment_date (DATE)
    if workdetails[6]:  # Check testride_id, not allotment_date
        testrideid = workdetails[6]
        curs.execute("DELETE from `work_allotment` Where `testride_id` = %s", [testrideid])
        curs.execute("DELETE from `booktestrides` Where `id` = %s", [testrideid])
    else:
        curs.execute("DELETE from `work_allotment` Where `work_id` = %s", [workdetails[0]])
    conn.commit()
    curs.close()
    return redirect(url_for('activeworks'))        

hashcode = {}


@app.route("/passwordhashing", methods=["GET", "POST"])
def passwordhashing():
    if request.method == "POST":
        password = request.form["password"]
        hashed_password = sha256_crypt.hash(password)
        print(hashed_password)
        hashcode["hash"] = hashed_password
    return render_template("hashingpassword.html")


@app.route("/verifypasslit", methods=["GET", "POST"])
def verifypasslit():
    if request.method == "POST":
        password = request.form["password"]
        hashed_password = hashcode["hash"]
        print(hashed_password)
        if sha256_crypt.verify(password, hashed_password):
            return "Password Matched"
        else:
            return "Password not matched"
    return render_template("verifypasslit.html")


# def allowed_file(filename):
#     return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/message", methods=["GET", "POST"])
def message():
    if request.method == "POST":
        msg = Message(
            "Hello", sender="noone@demo.com", recipients=["shaikmohdhuz@gmail.com"]
        )
        msg.body = "Hello Flask message sent from Flask-Mail"
        mail.send(msg)
        return "Sent Email"
    return render_template("message.html")

result = ''

def testRideIdGenerator():
    curs = conn.cursor(buffered=True)
    curs.execute("SELECT Max(id) from booktestrides")
    count = curs.fetchone()
    if count[0]:
        return count[0] + 1
    else:
        return 1450001


@app.route('/booktestdrive/<carid>', methods=['GET', 'POST'])
def testdrive(carid):
    curs = conn.cursor(buffered=True)
    # Check if car is available (not sold)
    curs.execute('SELECT * FROM car_details where id = %s AND bymrm = 1', [carid])
    cardetails = curs.fetchall()
    
    # If car not found or already sold, redirect to test drive list
    if not cardetails:
        return redirect(url_for('testdrive_list'))
    path = "C:/Users/ateeq/Documents/Mr Motor V2/Static/Images/uploads/license"
    if request.method == 'POST':
        userid = session['userid']
        testdriveid = testRideIdGenerator() 
        phone = request.form['phoneNo']
        Doorno = request.form['doorNo']
        Street = request.form['street']
        locality = request.form['locality']
        city = request.form['city']
        state = request.form['state']
        driverslicense = request.form['driversLicense']
        file = request.files['DLimage']
        presentdate = request.form['presentdate']
        bookingdate = request.form['bookingdate']
        
        # Convert date strings to proper MySQL date format
        from datetime import datetime
        try:
            # Parse and reformat dates to ensure MySQL compatibility
            present_date_formatted = datetime.strptime(presentdate, '%Y-%m-%d').strftime('%Y-%m-%d')
            booking_date_formatted = datetime.strptime(bookingdate, '%Y-%m-%d').strftime('%Y-%m-%d')
        except ValueError:
            # If date parsing fails, use current date
            from datetime import date
            present_date_formatted = date.today().strftime('%Y-%m-%d')
            booking_date_formatted = date.today().strftime('%Y-%m-%d')
        
        filename = file.filename
        extension = filename.rsplit(".", 1)[1].lower()
        modfile = str(phone) + str(userid) + '.' + extension
        uploadpath = path + "/" + modfile
        
        # Create directory if it doesn't exist
        import os
        os.makedirs(path, exist_ok=True)
        
        file.save(uploadpath)
        curs.execute("INSERT INTO `booktestrides` ( `id`, `car_id`, `status`, `user_id`, `doorno`, `street`, `locality`, `City`, `State`, `Driverlicence`, `bookingdate`, `testridedate`, `img path`, `Active`) VALUES ( %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s )", [testdriveid, carid, 1, userid, Doorno, Street, locality, city, state, driverslicense, present_date_formatted, booking_date_formatted, uploadpath, 0])
        conn.commit()
        curs.close()
        return redirect(url_for('mytestrides'))   
    return render_template('testdrive.html', cardetails=cardetails)


@app.route('/mytestrides', methods=['GET', 'POST'])
def mytestrides():
    carids = []
    carname = []
    curs = conn.cursor(buffered=True)
    userid = session['userid']
    curs.execute('SELECT * FROM usertestdrives where user_id = %s', [userid])
    testrides = curs.fetchall()
    curs.execute('SELECT * FROM booktestrides where user_id = %s', [userid])
    activetestrides = curs.fetchall()
    for i in activetestrides:
        carids.append(i[1])
        
    for j in range(len(carids)):
        curs.execute('SELECT carname from car_details where id = %s', [carids[j]])
        car = curs.fetchall()
        carname.append(car)
    return render_template('mytestrides.html', testrides=testrides, activetestrides=activetestrides, carname=carids, car=carname)


@app.route('/testride/<int:testrideid>')
def detailsAboutTestRide(testrideid):
    if session['userid']:
        curs = conn.cursor()
        curs.execute('SELECT * from userdetails where id = %s', [session['userid']])
        userdetails = curs.fetchone()
        curs.execute('SELECT * from usertestdrives Where id = %s', [testrideid])
        pasttestrides = curs.fetchone()
        curs.execute('SELECT * from booktestrides Where id = %s', [testrideid])
        presenttestrides = curs.fetchone()
        if pasttestrides:
            curs.execute('SELECT * from car_details where id = %s', [pasttestrides[1]])
            cardetails = curs.fetchone()
            return render_template('detailsofTestRide.html', testridedetails=pasttestrides, cardetails=cardetails, user = userdetails)
        elif presenttestrides:
            curs.execute('SELECT * from car_details where id = %s', [presenttestrides[1]])
            cardetails = curs.fetchone()
            return render_template('detailsofTestRide.html', testridedetails=presenttestrides, cardetails=cardetails, user = userdetails)
        else:
            return render_template('detailsofTestRide.html' ,message="Sorry Can't find details")
    else:
        return redirect(url_for('userlogin')) 

@app.route('/testride/canceltestride/<int:testrideid>')
def canceltestride(testrideid):
    curs = conn.cursor()
    curs.execute('DELETE FROM booktestrides WHERE id = %s', [testrideid])
    return redirect(url_for('mytestrides'))
    
@app.route('/allotedwork', methods=["GET", "POST"])
def allotment():
    curs = conn.cursor()
    curs.execute('SELECT * FROM `admin` where admin_email = %s', [session['admin']])
    admin = curs.fetchall()
    curs.execute("SELECT * from work_allotment where status = %s", [0])
    work = curs.fetchall()
    return render_template('workhistory.html',admindetails = admin, work=work)

@app.route("/activeworks")
def activeworks():
    curs = conn.cursor()
    curs.execute('SELECT * FROM `admin` where admin_email = %s', [session['admin']])
    admin = curs.fetchall()
    curs.execute("SELECT * from work_allotment where status = %s", [1])
    work = curs.fetchall()
    return render_template('activework.html',admindetails = admin, work=work)

@app.route('/testridepending')
def testridepending():
    curs = conn.cursor()
    curs.execute('SELECT * FROM `admin` where admin_email = %s', [session['admin']])
    admin = curs.fetchall()
    curs.execute('SELECT * from booktestrides')
    testride = curs.fetchall()
    return render_template('testridepending.html',admindetails = admin,testride = testride)

@app.route('/bookedtestrides')
def bookedtestrides():
    adminid = session["adminid"]
    curs = conn.cursor()
    curs.execute('SELECT * from admin where id = %s', [adminid])
    admindetails = curs.fetchall()
    curs.execute('SELECT * FROM usertestdrives')
    testrides = curs.fetchall()
    conn.commit()
    curs.close()
    return render_template('bookedtestride.html', testrides = testrides, admindetails = admindetails)

@app.route('/testride/printstatement/<int:testrideid>')
def printstatement(testrideid):
    curs = conn.cursor();
    curs.execute('SELECT * from userdetails where id = %s', [session['userid']])
    userdetails = curs.fetchone()
    curs.execute('SELECT * from usertestdrives Where testride_id = %s', [testrideid])
    pasttestrides = curs.fetchone();
    curs.execute('SELECT * from booktestrides Where id = %s', [testrideid])
    presenttestrides = curs.fetchone();
    if pasttestrides:
        curs.execute('SELECT * from car_details where id = %s', [pasttestrides[1]])
        cardetails = curs.fetchone()
        return render_template('printtestridedetails.html', testridedetails=pasttestrides, cardetails=cardetails, user = userdetails)
    elif presenttestrides:
        curs.execute('SELECT * from car_details where id = %s', [presenttestrides[1]])
        cardetails = curs.fetchone()
        return render_template('printtestridedetails.html', testridedetails=presenttestrides, cardetails=cardetails, user = userdetails)
    else:
        return render_template('printtestridedetails.html' ,message="Sorry Can't find details")


@app.route('/sellcars', methods = ["GET", "POST"])
def userselling():
    user = session['userid']
    print(user)
    curs = conn.cursor(buffered=True)
    curs.execute("SELECT * FROM `brand`")
    brands = curs.fetchall()
    form = caruploadform()
    if request.method == "POST":
        # Basic Details
        images = request.files.getlist('Cars')
        brandname = request.form["brandname"]
        car = request.form["carname"]
        carname = car.strip()
        timestamp = request.form["timestamp"]
        curs = conn.cursor()
        # SPECIFICATION DETAILS
        color = request.form["color"]
        cartype = request.form["cartype"]
        fuelcapacity = request.form["tank_capacity"]
        price = request.form["price"]
        modelyear = request.form["modelyear"]
        kmdriven = request.form['kmDriven']
        Seats = request.form['seats']
        Drive_type = request.form['drive_type']
        Doors = request.form['doors']
        
        # brandid = brand[0] + 1

        # ENGINE DETAILS
        cubicCapacity = request.form["cc"]
        cylinders = request.form["cylinders"]
        engineModel = request.form["engine-model"]
        fuel = request.form["fuel"]
        mileage = request.form["mileage"]
        transmission = request.form["transmission"]

        # Registration Details
        registration = request.form['registration']
        registrationyear = request.form['registrationyear']

        folder = carfoldercreation(brandname, carname, modelyear, timestamp)
        print(folder)
        if folder == 0:
            print(folder)
            return render_template('sell.html', form=form, admindetails=admindetails, brands=brands, message='Car Already Exists')
        else:
            foldername = "Static/Images/uploads/" + brandname + "/" + folder + "/"
            filecount = 0
            extensions = [];
            for file in images:
                filename = file.filename
                extension = filename.rsplit(".", 1)[1].lower()
                filecount += 1
                modefilename = str(filecount) + "." + extension
                # extensions += extension + ','
                extensions.append(extension)
                file.save(foldername + modefilename)
                path = foldername
                print(foldername)            
        # Query to store the car details
            extensionsInJson = json.dumps(extensions)
            curs.execute(
            "INSERT INTO `car_details` ( `id`, `brand`, `imgpath`, `ontestride`, `price`, `cubic_Capacity`, `cylinders_count`, `engine_model`, `fueltype`, `mileage`, `transmission`, `color`, `cartype`, `tank_capacity`, `modelyear`, `Carname`, `imagecount`, `extensions`, `kmdriven`, `seats`, `doors`, `drivetype`, `registerationstate`, `registerationYear`, `userid`, `bymrm`) VALUES ( %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s );",
            [folder, brandname, path, 0, price, cubicCapacity, cylinders, engineModel, fuel, mileage, transmission, color, cartype, fuelcapacity, modelyear, carname, filecount, extensionsInJson, kmdriven, Seats, Doors, Drive_type, registration, registrationyear, user, 0],
            )
        
            conn.commit()
            curs.close()
            return render_template('sell.html', form=form, admindetails=admindetails, brands=brands, successmessage='File uploaded successfully')
    return render_template(
        "sell.html", form=form, admindetails=admindetails, brands=brands
    )
        
 
@app.route('/finance')
def finance():
    return render_template('finance.html', session=session)

# Checkout route for buying cars
@app.route('/checkout/<carid>')
def checkout(carid):
    # Check if user is logged in
    if 'userid' not in session:
        return redirect(url_for('userlogin'))
    
    curs = conn.cursor(buffered=True)
    # Check if car is available (not sold)
    curs.execute('SELECT * FROM car_details WHERE id = %s AND bymrm = 1', [carid])
    car_details = curs.fetchone()
    curs.close()
    
    # If car not found or already sold, redirect to products
    if not car_details:
        return redirect(url_for('products'))
    
    return render_template('checkout.html', car_details=car_details)

@app.route('/checkout/<carid>', methods=['POST'])
def process_checkout(carid):
    if 'userid' not in session:
        return redirect(url_for('userlogin'))
    
    curs = conn.cursor(buffered=True)
    
    # Get car details and verify it's still available
    curs.execute('SELECT * FROM car_details WHERE id = %s AND bymrm = 1', [carid])
    car_details = curs.fetchone()
    
    # If car not found or already sold, redirect to products
    if not car_details:
        curs.close()
        return redirect(url_for('products'))
    
    # Get form data
    buyer_user_id = session['userid']
    seller_user_id = car_details[24]  # userid from car_details
    total_amount = int(car_details[4]) + 22500  # car price + additional fees
    
    first_name = request.form['firstName']
    last_name = request.form['lastName']
    email = request.form['email']
    phone = request.form['phone']
    address = request.form['address']
    city = request.form['city']
    state = request.form['state']
    pincode = request.form['pincode']
    payment_method = request.form['paymentMethod']
    notes = request.form.get('notes', '')
    
    delivery_address = f"{address}, {city}, {state} - {pincode}"
    
    # Insert purchase record (let MySQL auto-generate the id)
    curs.execute("""
        INSERT INTO purchases 
        (car_id, buyer_user_id, seller_user_id, total_amount, payment_method, 
         delivery_address, phone_number, status, notes) 
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, [carid, buyer_user_id, seller_user_id, total_amount, 
          payment_method, delivery_address, phone, 'Confirmed', notes])
    
    # Get the auto-generated purchase ID
    purchase_id = curs.lastrowid
    
    # Mark car as sold (set bymrm = 0 to hide from listings)
    curs.execute("UPDATE car_details SET bymrm = 0 WHERE id = %s", [carid])
    
    conn.commit()
    curs.close()
    
    return render_template('purchase_success.html', 
                         purchase_id=purchase_id, 
                         car_details=car_details,
                         total_amount=total_amount)

# Test drive listing page
@app.route('/testdrive_list')
def testdrive_list():
    curs = conn.cursor(buffered=True)
    # Get all available cars (bymrm = 1) excluding current user's listings
    if 'userid' in session:
        curs.execute('SELECT * FROM car_details WHERE bymrm = 1 AND userid != %s', [session['userid']])
    else:
        curs.execute('SELECT * FROM car_details WHERE bymrm = 1')
    cars = curs.fetchall()
    curs.close()
    return render_template('testdrive_list.html', cars=cars)
 
@app.route('/rproducts')
def productspage():
    return render_template('productspage.html')

# User orders/purchase history page
@app.route('/my-orders')
def my_orders():
    if 'userid' not in session:
        return redirect(url_for('userlogin'))
    
    curs = conn.cursor(buffered=True)
    # Get all purchases made by the current user with car details
    query = """
        SELECT p.*, c.* 
        FROM purchases p
        JOIN car_details c ON p.car_id = c.id
        WHERE p.buyer_user_id = %s
        ORDER BY p.purchase_date DESC
    """
    curs.execute(query, [session['userid']])
    orders = curs.fetchall()
    curs.close()
    
    return render_template('my_orders.html', orders=orders)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port="9000")




