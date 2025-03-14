import os

from flask import Flask, redirect, render_template, request, session, url_for

from lib.database_connection import get_flask_database_connection
from lib.property import Property
from lib.property_repository import PropertyRepository
from lib.user import User
from lib.user_repository import UserRepository

app = Flask(__name__)
app.secret_key = "ssshhhhhh"

"""
/homepage       (get listings)
/signup         (create users)
/login          ()
/dashboard      (find user details, update user details, delete user details, get user listings)
/listing/id     (find listing / update / delete / add availability / delete availability)
/listing/add    (Create listings)
"""


@app.errorhandler(404)
def page_not_found(error):
    """Return 404 page on 404 error."""
    return render_template("errors/404.html"), 404


@app.errorhandler(403)
def page_not_allowed(error):
    """Return 403 error on 403 error."""
    return render_template("errors/403.html"), 403


@app.route("/", methods=["GET"])
def get_index():
    connection = get_flask_database_connection(app)
    listing_repository = PropertyRepository(connection)
    listings = listing_repository.get()
    return render_template("index.html", listings=listings)


@app.route("/signup", methods=["GET"])
def get_signup():
    connection = get_flask_database_connection(app)
    return render_template("user_details/signup.html")


@app.route("/signup", methods=["POST"])
def submit_signup():
    connection = get_flask_database_connection(app)
    # on successful sign up, user redirected to homepage
    return redirect(url_for("get_index"))


@app.route("/login", methods=["GET"])
def get_login():
    user_id = session.get("user_id")
    if user_id:
        return redirect(url_for("get_dashboard"))
    return render_template("user_details/login.html")


@app.route("/login", methods=["POST"])
def submit_login():
    connection = get_flask_database_connection(app)
    user_repository = UserRepository(connection)
    username: str = request.form["username"]
    password: str = request.form["password"]
    user_id = user_repository.check_user_exists(username, password)
    if user_id:
        session["user_id"] = user_id
        return redirect(url_for("get_dashboard"))
    return render_template("user_details/login.html")


@app.route("/signup", methods=["GET"])
def get_signup_page():
    return render_template("user_details/signup.html")


@app.route("/signup", methods=["POST"])
def signup():
    connection = get_flask_database_connection(app)
    user_repository = UserRepository(connection)
    user = User(
        None,
        request.form["username"],
        request.form["email"],
        request.form["phone_number"],
        request.form["password"],
    )
    if user_repository.add(user):
        return redirect("/dashboard")
    return render_template("user_details/signup.html")


@app.route("/dashboard", methods=["GET"])
def get_dashboard() -> str:
    connection = get_flask_database_connection(app)
    user_repository = UserRepository(connection)
    # Get user_id from session
    # IF NO SESSION ID, return 403 error
    # else, continue
    user = user_repository.find(user_id)
    # Get all listings by user ID (join request?)
    if user:
        return render_template("user_details/dashboard.html", user=user)
    return render_template("404.html"), 404


@app.route("/listing/<int:listing_id>")
def get_single_listing(listing_id: int) -> str:
    connection = get_flask_database_connection(app)
    listing_repository = PropertyRepository(connection)
    listing = listing_repository.find(listing_id)
    if listing:
        return render_template("listings/single_listing.html", listing=listing)
    return render_template("error/404.html"), 404


@app.route("/listing/add", methods=["GET"])
def get_new_listing():
    return render_template("listings/add_listing.html")


@app.route("/listing/add", methods=["POST"])
def submit_new_listing() -> str:
    connection = get_flask_database_connection(app)
    property_repository = PropertyRepository(connection)
    listing = Property(
        None,
        request.form["name"],
        request.form["price"],
        request.form["description"],
        request.form["location"],
        request.form["image"],
        user_id=session.get["user_id"],
    )
    listing_id = property_repository.add(listing)
    if listing_id:
        return redirect(f"/listing/{listing_id}")
    return render_template("listings/add_listing.html")


# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", 5001)))
