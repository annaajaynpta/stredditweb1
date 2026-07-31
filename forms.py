from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, PasswordField, SubmitField


class PostForm(FlaskForm):
    title = StringField("Title")
    content = TextAreaField("Content")
    submit = SubmitField("Post")

class SignUp(FlaskForm):
    username = StringField("Username")
    password = PasswordField("Password")
    submit = SubmitField("SignUp")

class LoginForm(FlaskForm):
    username = StringField("Username")
    password = PasswordField("Password")
    submit = SubmitField("Login")