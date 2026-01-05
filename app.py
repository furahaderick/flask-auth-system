from dotenv import load_dotenv
load_dotenv()

import os

from flask import Flask, render_template, redirect, url_for, flash
from flask_login import LoginManager, login_required, login_user, logout_user, current_user
from sqlalchemy.orm import Session

from models.users import db, init_models, User
from forms.login_form import LoginForm
from forms.register_form import RegisterForm

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
db.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = "login"
init_models(app)

@login_manager.user_loader
def load_user(user_id):
    with Session(db.engine) as session:
        return session.get(User, int(user_id))
    

@app.route("/")
@login_required
def index():
    if not current_user.is_authenticated:
        return redirect(url_for("login"))
    return render_template("index.html", title="Dashboard", username=current_user.username)


@app.route("/login", methods=["GET", "POST"])
def login():    
    if current_user.is_authenticated:
        return redirect(url_for("index"))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=True)
            flash("User logged in successfully", "success")
            return redirect(url_for("index"))
        else:
            flash("Invalid credentials", "danger")
    
    return render_template("login.html", form=form)

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))

@app.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash("User registered successfully. Proceed to login", "success")
        return redirect(url_for("login"))
    return render_template("register.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)