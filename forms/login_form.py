from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired

class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired("A username is required")])
    password = PasswordField("Password", validators=[DataRequired("PAssword is required")])
    submit = SubmitField("Sign in")