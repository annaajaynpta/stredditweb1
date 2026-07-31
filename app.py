from flask import Flask, render_template, redirect, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from forms import PostForm, SignUp, LoginForm
from models import db, Post, User
import os

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-key")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///streddit.db"

db.init_app(app)


@app.route("/")
def home():
    print(session)
    posts = Post.query.all()

    return render_template(
        "home.html",
        posts=posts

    )

@app.route("/profile")
def profile():

    if "user_id" not in session:
        flash("Please login first.")
        return redirect("/login")

    user = User.query.get(session["user_id"])

    return render_template(
        "profile.html",
        user=user
    )

@app.route("/signup", methods=["GET","POST"])
def signup():
    print("SIGNUP ROUTE")
    signup = SignUp()
    if signup.validate_on_submit():

        existing_user = User.query.filter_by(
            username = signup.username.data
        ).first()

        if existing_user :
            flash("username already exits!,Try again")
            return render_template(
            "signup.html",
            signup=signup
            )

        hashed = generate_password_hash(signup.password.data)

        new_login = User(
            username=signup.username.data,
            hash_password=hashed

        )
    
        db.session.add(new_login)
        db.session.commit()
        
        return redirect("/login")
    return render_template("signup.html",  signup=signup)

@app.route("/login", methods=["GET", "POST"])
def login():

    login_form = LoginForm()


    if login_form.validate_on_submit():

        user = User.query.filter_by(
            username=login_form.username.data
        ).first()


        if user and check_password_hash(
            user.hash_password,
            login_form.password.data
        ):
            session["user_id"] = user.id

            return redirect("/")


    return render_template(
        "login.html",
        login_form=login_form
    )

@app.route("/create", methods=["GET", "POST"])
def create():

    if "user_id" not in session:
        flash("Please login first to create a post.")
        return redirect("/login")

    form = PostForm()

    if form.validate_on_submit():

        new_post = Post(
            title=form.title.data,
            content=form.content.data,
            user_id=session["user_id"]
        )

        db.session.add(new_post)
        db.session.commit()

        return redirect("/")

    return render_template(
        "create_post.html",
        template_form=form
    )
@app.route("/delete/<post_id>",methods=["POST"])
def delete(post_id):
    post = Post.query.get(post_id)

    db.session.delete(post)
    db.session.commit()
    flash("Post deleted successfully!")
    return redirect("/profile")
   
with app.app_context():
    db.create_all()

@app.route("/logout")
def logout():

    session.clear()

    flash("You have been logged out.")

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)