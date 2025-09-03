from datetime import date
import random
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean, Float
from flask_login import UserMixin, LoginManager
from config import Config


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
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    map_url: Mapped[str] = mapped_column(String(100), nullable=False)
    img_url: Mapped[str] = mapped_column(String(100), nullable=False)
    location: Mapped[str] = mapped_column(String(50), nullable=False)
    has_sockets: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_toilet: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_wifi: Mapped[bool] = mapped_column(Boolean, nullable=False)
    can_take_calls: Mapped[bool] = mapped_column(Boolean, nullable=False)
    seats: Mapped[int] = mapped_column(Integer, nullable=False)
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


# LOCATION COLLECTING
def locations():
    global LOCATIONS

    all_locations = Cafes.query.order_by(Cafes.location).all()
    for cafe in all_locations:
        if cafe.location not in LOCATIONS:
            LOCATIONS.append(cafe.location)


# ------------------------------------------------ APP ROUTES (VISITOR) ------------------------------------------------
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


if __name__ == '__main__':
    app.run(debug=True)
