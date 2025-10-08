from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    SubmitField,
    FileField,
    SelectField,
    IntegerField,
)
from wtforms.validators import InputRequired, Email, EqualTo, length


class LoginForm(FlaskForm):
    email = StringField("Email", validators=[InputRequired(), Email()])
    password = PasswordField(
        "Password", validators=[InputRequired(), length(min=8, message=None)]
    )
    submit = SubmitField("Login")


class SignUpForm(FlaskForm):
    fullname = StringField("Fullname", validators=[InputRequired()])
    email = StringField("Email", validators=[InputRequired(), Email()])
    password = PasswordField(
        "Password",
        validators=[
            InputRequired(),
            length(min=8, message=None),
            EqualTo("confirm", message="Passwords must match"),
        ],
    )
    confirm = PasswordField("Repeat Password")
    submit = SubmitField("Sign Up")


class ForgetForm(FlaskForm):
    email = StringField("Email", validators=[InputRequired(), Email()])
    submit = SubmitField("Submit")


class ResetPasswordForm(FlaskForm):
    password = PasswordField(
        "Password",
        validators=[
            InputRequired(),
            length(min=8, message=None),
            EqualTo("confirm", message="Passwords must match"),
        ],
    )
    confirm = PasswordField("Repeat Password")
    submit = SubmitField("Reset Password")


class employeeloginForm(FlaskForm):
    empid = StringField(
        "Employee Id",
        validators=[
            InputRequired(),
            length(min=8, message=None),
        ],
    )
    password = PasswordField(
        "Password", validators=[InputRequired(), length(min=8, message=None)]
    )
    submit = SubmitField("Login")


class caruploadform(FlaskForm):
    file = FileField("File", validators=[InputRequired()])
    brandname = StringField("Brand Name", validators=[InputRequired()])
    carname = StringField("Car Name", validators=[InputRequired()])
    submit = SubmitField("Upload")


class adminform(FlaskForm):
    file = FileField("File", validators=[InputRequired()])
    name = StringField("Name", validators=[InputRequired()])
    Adminid = StringField("Admin Id", validators=[InputRequired()])
    email = StringField("Email", validators=[InputRequired(), Email()])
    password = PasswordField("Password", validators=[InputRequired()])
    submit = SubmitField("Add")


class masterform(FlaskForm):
    masterkey = StringField("Master Key", validators=[InputRequired()])
    password = PasswordField("Password", validators=[InputRequired()])
    # key = StringField("Key", validators=[InputRequired()])
    submit = SubmitField("Login")


class mastercreationform(FlaskForm):
    masterkey = StringField("Master Key", validators=[InputRequired()])
    password = PasswordField("Password", validators=[InputRequired()])
    name = StringField("Name", validators=[InputRequired()])
    email = StringField("Email", validators=[InputRequired()])
    Phoneno = IntegerField("Phone no", validators=[InputRequired()])
    submit = SubmitField("Create")
