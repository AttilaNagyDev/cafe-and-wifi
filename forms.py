from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, EmailField
from wtforms.fields.simple import PasswordField, URLField, BooleanField
from wtforms.validators import DataRequired, URL, Email, Length


# RegisterForm to register user
class RegisterForm(FlaskForm):
    name = StringField(validators=[DataRequired(message="Name is required"),
                                   Length(max=100, message="Name can be maximum 100 characters")])
    email = EmailField(validators=[DataRequired(message="Email is required"),
                                   Email(message="Please enter a valid email")])
    password_1 = PasswordField(validators=[DataRequired(message="Password is required"),
                                           Length(min=8, message="Password must be at least 8 characters")])
    password_2 = PasswordField(validators=[DataRequired(message="Password is required"),
                                           Length(min=8, message="Password must be at least 8 characters")])
    submit = SubmitField()


# LoginForm to log in user
class LoginForm(FlaskForm):
    email = EmailField(validators=[DataRequired(message="Your email is required to login"),
                                   Email("Please enter a valid email")])
    password = PasswordField(validators=[DataRequired(message="Your password is required to login")])
    submit = SubmitField()
