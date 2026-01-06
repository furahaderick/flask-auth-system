from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, EmailField
from wtforms.validators import DataRequired, Email

class RegisterForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired("Please enter a username")])
    email = EmailField("Email", validators=[Email("Enter a valid email address")])
    password = PasswordField("Password", validators=[DataRequired("Please enter a password")])
    submit = SubmitField("Sign up")


