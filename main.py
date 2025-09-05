from datetime import date
import random
from flask import Flask, render_template, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean, Float
from flask_login import UserMixin, LoginManager, login_user, logout_user, login_required
from werkzeug.security import generate_password_hash, check_password_hash
from config import Config
from forms import RegisterForm, LoginForm, AddCafeForm


# ---------------------------------------------- FLASK APP INITIALIZATION ----------------------------------------------
# Initialize Flask app
app = Flask(__name__)

# Load configuration and credentials from config.py
app.config.from_object(Config)

# Make 'year' variable available in all templates
app.jinja_env.globals['year'] = date.today().strftime('%Y')

# Global Locations list
LOCATIONS = []
app.jinja_env.globals['LOCATIONS'] = LOCATIONS

# -------------------------------------------- LOGIN MANAGER CONFIGURATION ---------------------------------------------
# Configure Flask-Login's Login Manager
login_manager = LoginManager()
login_manager.init_app(app)


# Create a user_loader callback
@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# ------------------------------------------- DATABASE DEFINITIONS AND MODELS ------------------------------------------
# Create Base class for db from Declarativebase superclass
class Base(DeclarativeBase):
    pass


# Create db object
db = SQLAlchemy(app, model_class=Base)


# Projects Table
class Cafes(db.Model):
    __tablename__ = 'cafe'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    map_url: Mapped[str] = mapped_column(String(250), nullable=False)
    img_url: Mapped[str] = mapped_column(String(250), nullable=False)
    location: Mapped[str] = mapped_column(String(50), nullable=False)
    has_sockets: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_toilet: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_wifi: Mapped[bool] = mapped_column(Boolean, nullable=False)
    can_take_calls: Mapped[bool] = mapped_column(Boolean, nullable=False)
    seats: Mapped[str] = mapped_column(String(7), nullable=False)
    coffee_price: Mapped[float] = mapped_column(Float, nullable=False)


# Users Table
class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(100), nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(100), nullable=False)


# Create Database and Tables
with app.app_context():
    db.create_all()


# --------------------------------------------------- GET LOCATIONS ----------------------------------------------------
def locations():
    global LOCATIONS

    all_locations = Cafes.query.order_by(Cafes.location).all()
    for cafe in all_locations:
        if cafe.location not in LOCATIONS:
            LOCATIONS.append(cafe.location)

    LOCATIONS.sort()


# ---------------------------------------------------- APP ROUTES  -----------------------------------------------------
@app.route('/')
def home():
    locations()
    return render_template('index.html')


@app.route('/all_cafes')
def all_cafes():
    locations()
    cafes = Cafes.query.all()
    return render_template('all_cafes.html', cafes=cafes)


@app.route('/random_cafe')
def random_cafe():
    cafe = random.choice(Cafes.query.all())
    return render_template('random_cafe.html', cafe=cafe)


@app.route('/search_cafe/<location>')
def search_cafe(location):
    cafes = Cafes.query.filter_by(location=location).all()
    return render_template('search_cafe.html', cafes=cafes, location=location)


@app.route('/add_cafe', methods=['GET', 'POST'])
@login_required
def add_cafe():

    form = AddCafeForm()

    all_cafe_names = [cafe.name for cafe in Cafes.query.all()]

    if form.name.data in all_cafe_names:
        flash('This Café is already on the list')
        return redirect(url_for('add_cafe'))

    if form.validate_on_submit():

        name = form.name.data
        map_url = form.map_url.data
        img_url = form.img_url.data
        location = form.location.data
        has_sockets = form.has_sockets.data
        has_toilet = form.has_toilet.data
        has_wifi = form.has_wifi.data
        can_take_calls = form.can_take_calls.data
        seats = form.seats.data
        coffee_price = form.coffee_price.data

        new_cafe = Cafes(name=name,
                         map_url=map_url,
                         img_url=img_url,
                         location=location,
                         has_sockets=has_sockets,
                         has_toilet=has_toilet,
                         has_wifi=has_wifi,
                         can_take_calls=can_take_calls,
                         seats=seats,
                         coffee_price=coffee_price)

        db.session.add(new_cafe)
        db.session.commit()

        return redirect(url_for('all_cafes'))

    return render_template('add_cafe.html', form=form)



@app.route('/edit_cafe/<cafe_id>', methods=['GET', 'POST'])
@login_required
def edit_cafe(cafe_id):

    # Get Café by its ID
    cafe_to_edit = db.get_or_404(Cafes, cafe_id)

    # Populate form with the Café's data
    edit_form = AddCafeForm(obj=cafe_to_edit)

    # If form is filled with valid data, update Café record
    if edit_form.validate_on_submit():
        cafe_to_edit.name = edit_form.name.data
        cafe_to_edit.map_url = edit_form.map_url.data
        cafe_to_edit.img_url = edit_form.img_url.data
        cafe_to_edit.location = edit_form.location.data
        cafe_to_edit.has_sockets = edit_form.has_sockets.data
        cafe_to_edit.has_toilet = edit_form.has_toilet.data
        cafe_to_edit.has_wifi = edit_form.has_wifi.data
        cafe_to_edit.can_take_calls = edit_form.can_take_calls.data
        cafe_to_edit.seats = edit_form.seats.data
        cafe_to_edit.coffee_price = edit_form.coffee_price.data
        db.session.commit()
        return redirect(url_for('all_cafes'))

    return render_template("add_cafe.html", form=edit_form)


@app.route('/delete_cafe/<cafe_id>', methods=['GET', 'POST'])
@login_required
def delete_cafe(cafe_id):

    global LOCATIONS

    # Get Café by its ID
    cafe_to_delete = db.get_or_404(Cafes, cafe_id)

    LOCATIONS.remove(cafe_to_delete.location)

    db.session.delete(cafe_to_delete)
    db.session.commit()
    return redirect(url_for('all_cafes'))


# -------------------------------------------------- USER MANAGEMENT ---------------------------------------------------
@app.route('/register', methods=['GET', 'POST'])
def register():

    form = RegisterForm()

    if form.validate_on_submit():

        # Check if user already exists in the database
        existing_user = User.query.filter_by(email=form.email.data).first()

        if existing_user:
            flash('This email is already registered')
            return redirect(url_for('register'))
        else:
            name = form.name.data
            email = form.email.data
            password = form.password.data
            confirm_password = form.confirm_password.data

            # Check if passwords match
            if password != confirm_password:
                flash('Passwords do not match')
                return redirect(url_for('register'))
            else:
                hashed_password = generate_password_hash(password, method='pbkdf2:sha256', salt_length=8)

            # If everything is good, register user to the database
            new_user = User(name=name, email=email, hashed_password=hashed_password)
            db.session.add(new_user)
            db.session.commit()

            login_user(new_user)

            return redirect(url_for('home'))

    return render_template('register.html', form=form)


@app.route('/login', methods=['GET', 'POST'])
def login():

    form = LoginForm()

    if form.validate_on_submit():

        # First check if the user email is already registered in the database
        existing_user = User.query.filter_by(email=form.email.data).first()

        # If the user exists in the database and the entered password matches with the record, login user
        if existing_user:

            # Check entered password with the database record
            checked_password = check_password_hash(existing_user.hashed_password, form.password.data)

            if checked_password:
                login_user(existing_user)
                return redirect(url_for('home'))
            else:
                flash("Wrong password")
                return redirect(url_for('login'))

        else:
            flash("This email is not registered yet")
            return redirect(url_for('register'))

    return render_template('login.html', form=form)


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))


if __name__ == '__main__':
    # app.run(debug=True)  # Only for testing and debugging - NOT FOR PRODUCTION
    app.run(debug=False)
