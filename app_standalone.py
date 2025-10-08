from flask import Flask, render_template, redirect, url_for, request, session, flash, jsonify
import jinja2
from flask_mail import Mail, Message
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
from passlib.hash import sha256_crypt
from password_strength import PasswordPolicy
import re
import os
import json
from flask_cors import CORS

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
app.config["MAIL_USERNAME"] = ""
app.config["MAIL_PASSWORD"] = ""
app.config["MAIL_USE_TLS"] = False
app.config["MAIL_USE_SSL"] = True
mail = Mail(app)

app.app_context().push()

# Use SQLite for standalone testing
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///mr_motor.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "dfewfew123213rwdsgert34tgfd1234trgf"
UPLOAD_FOLDER = "Static/Images/uploads"
ALLOWED_EXTENSIONS = {"txt", "pdf", "png", "jpg", "jpeg", "gif"}

db = SQLAlchemy(app)

# Define database models for SQLite
class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    admin_name = db.Column(db.String(250))
    admin_email = db.Column(db.String(250), unique=True)
    password = db.Column(db.String(250))

class UserDetails(db.Model):
    __tablename__ = 'userdetails'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(250))
    user_email = db.Column(db.String(250), unique=True)
    password = db.Column(db.String(500))
    hint = db.Column(db.String(250))
    hint_type = db.Column(db.String(100))

class Brand(db.Model):
    id = db.Column(db.String(50), primary_key=True)
    brand_name = db.Column(db.String(100))

class CarDetails(db.Model):
    __tablename__ = 'car_details'
    id = db.Column(db.String(100), primary_key=True)
    brand = db.Column(db.String(100))
    imgpath = db.Column(db.String(500))
    ontestride = db.Column(db.Integer, default=0)
    price = db.Column(db.Float)
    cubic_Capacity = db.Column(db.Integer)
    cylinders_count = db.Column(db.Integer)
    engine_model = db.Column(db.String(100))
    fueltype = db.Column(db.String(50))
    mileage = db.Column(db.Float)
    transmission = db.Column(db.String(50))
    color = db.Column(db.String(50))
    cartype = db.Column(db.String(50))
    tank_capacity = db.Column(db.Float)
    modelyear = db.Column(db.String(10))
    Carname = db.Column(db.String(100))
    imagecount = db.Column(db.Integer)
    extensions = db.Column(db.Text)  # JSON as text for SQLite
    kmdriven = db.Column(db.Integer)
    seats = db.Column(db.Integer)
    doors = db.Column(db.Integer)
    drivetype = db.Column(db.String(50))
    registerationstate = db.Column(db.String(100))
    registerationYear = db.Column(db.String(10))
    userid = db.Column(db.Integer, default=0)
    bymrm = db.Column(db.Integer, default=1)

# Global state tracking
Onlinecheck = {
    "user_online": False,
    "employee_online": False,
    "admin_online": False,
    "master_online": False,
}

admindetails = {}

# Initialize database
@app.before_first_request
def create_tables():
    db.create_all()
    
    # Add sample data if not exists
    if not Admin.query.first():
        admin = Admin(admin_name="Admin User", admin_email="admin@mrmotor.com", password="admin123")
        db.session.add(admin)
    
    if not Brand.query.first():
        brands = [
            Brand(id="TOY", brand_name="Toyota"),
            Brand(id="HON", brand_name="Honda"),
            Brand(id="MAR", brand_name="Maruti"),
            Brand(id="HYU", brand_name="Hyundai"),
            Brand(id="BMW", brand_name="BMW"),
        ]
        for brand in brands:
            db.session.add(brand)
    
    db.session.commit()

# Configuration for js/jsx files to run
@app.route('/static/<path:path>')
def send_static(path):
    response = send_from_directory('static', path)
    response.headers['Content-Type'] = 'application/javascript'
    return response

@app.route("/home")
@app.route("/")
def home():
    featuredCars = CarDetails.query.order_by(CarDetails.id.desc()).limit(5).all()
    return render_template("index.html", featuredcars=featuredCars)

@app.route("/adlogin", methods=["GET", "POST"])
def adminlogin():
    global admindetails
    if Onlinecheck["user_online"] == True or Onlinecheck["employee_online"] == True:
        return redirect(url_for("home"))
    else:
        if request.method == "POST":  
            adminid = request.form["email"]
            password = request.form["password"]
            admin = Admin.query.filter_by(admin_email=adminid).first()
            if admin and admin.password == password:
                session["admin"] = admin.admin_email
                Onlinecheck["admin_online"] = True
                session["adminid"] = admin.id
                return redirect(url_for("admindashboard"))
            else:
                return render_template("admin.html", message="Invalid Credentials")
        return render_template("admin.html")

@app.route("/adminlogout")
def adminlog():
    session.pop("admin", None)
    Onlinecheck["admin_online"] = False
    return redirect(url_for("home"))

@app.route("/admindashboard")
def admindashboard():
    if "admin" in session:
        admin = Admin.query.filter_by(admin_email=session["admin"]).first()
        return render_template("admindashboard.html", admindetails=[admin] if admin else [])
    else:
        return redirect(url_for("adminlogin"))

@app.route("/login", methods=["GET", "POST"])
def userlogin():
    form = LoginForm()
    if form.validate_on_submit():
        useremail = form.email.data
        password = form.password.data
        user = UserDetails.query.filter_by(user_email=useremail).first()
        if user:
            passwordverification = sha256_crypt.verify(password, user.password)
            if passwordverification:
                session["username"] = user.username
                session["userid"] = user.id
                Onlinecheck["user_online"] = True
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
    session.pop("userid", None)
    return redirect(url_for("userlogin"))

@app.route("/signup", methods=["GET", "POST"])
@app.route("/register", methods=["GET", "POST"])
def newuser():
    form = SignUpForm()
    if form.validate_on_submit():
        email = form.email.data
        existing_user = UserDetails.query.filter_by(user_email=email).first()
        
        if not existing_user:
            fullname = form.fullname.data
            password = sha256_crypt.hash(form.password.data)
            hint = request.form.get("hint", "")
            hinttype = request.form.get("hint_type", "")
            
            if hint == "" or hinttype == "default":
                return render_template(
                    "register.html",
                    hintmessage="Please fill in the hint and hint type",
                    form=form,
                )
            
            user = UserDetails(
                username=fullname,
                user_email=email,
                password=password,
                hint=hint,
                hint_type=hinttype
            )
            db.session.add(user)
            db.session.commit()
            return redirect(url_for("userlogin"))
        else:
            return render_template(
                "register.html", message="Email already exists", form=form
            )
    return render_template("register.html", message=False, form=form)

@app.route("/products", methods=["GET", "POST"])
def products():
    cars = CarDetails.query.all()
    brands = Brand.query.all()
    
    if request.method == "POST":
        # Filter logic would go here
        pass
    
    return render_template("products.html", cars=cars, brands=brands)

@app.route("/products/<carid>")
def productdisplay(carid):
    car = CarDetails.query.filter_by(id=carid).first()
    if car:
        return render_template("cardetails.html", cardetails=[car], message=None, uploader="Mr.Motor")
    else:
        return render_template("404.html")

@app.route("/about")
def about():
    return render_template('about.html')

@app.route("/<anynomus>")
def urlnotfound(anynomus):
    return render_template("404.html")

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
