from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, EmailField, FloatField
from wtforms.fields.simple import PasswordField, URLField, BooleanField
from wtforms.validators import DataRequired, URL, Email, Length


# Register Form
class RegisterForm(FlaskForm):
    name = StringField(validators=[DataRequired(message="Name is required"),
                                   Length(max=100, message="Name can be maximum 100 characters")])
    email = EmailField(validators=[DataRequired(message="Email is required"),
                                   Email(message="Please enter a valid email")])
    password = PasswordField(validators=[DataRequired(message="Password is required"),
                                           Length(min=8, message="Password must be at least 8 characters")])
    confirm_password = PasswordField(validators=[DataRequired(message="Password is required"),
                                           Length(min=8, message="Password must be at least 8 characters")])
    submit = SubmitField()


# Login Form
class LoginForm(FlaskForm):
    email = EmailField(validators=[DataRequired(message="Your email is required to login"),
                                   Email("Please enter a valid email")])
    password = PasswordField(validators=[DataRequired(message="Your password is required to login")])
    submit = SubmitField()


# Add Café Form
class AddCafeForm(FlaskForm):
    name = StringField(validators=[DataRequired(message="Name is required"),
                                   Length(max=100, message="Name can be maximum 100 characters")])
    map_url = URLField(validators=[DataRequired(message="Maps URL is required"),
                                   Length(max=100, message="URL can be maximum 100 characters"),
                                   URL(message="Please enter a valid URL")])
    img_url = URLField(validators=[DataRequired(message="Image URL is required"),
                                   Length(max=100, message="URL can be maximum 100 characters"),
                                   URL(message="Please enter a valid URL")])
    location = StringField(validators=[DataRequired(message="Location is required"),
                                       Length(max=50, message="Location can be maximum 50 characters")])
    has_sockets = BooleanField()
    has_toilet = BooleanField()
    has_wifi = BooleanField()
    can_take_calls = BooleanField()
    seats = StringField(validators=[DataRequired(message="Number of seats is required (e.g. 30, 20-30 or 30+)"),
                                    Length(max=7)])
    coffee_price = FloatField(validators=[DataRequired(
        message="Coffee price is required in £ (for an Espresso - e.g. 2 or 2.35)")])
    submit = SubmitField()
