import os

from flask import Flask, redirect, render_template, request, session

from lib.database_connection import get_flask_database_connection
from lib.property import Property

from lib.property_repository import PropertyRepository
from lib.user import User
from lib.user_repository import UserRepository

# Create a new Flask app
app = Flask(__name__)
app.secret_key = "ssshhhhhh"

# == Your Routes Here ==

# MVP
# homepage (/)
# login (/login)
# create user (/signup)
# my listings (/mylistings)
# add new listing (/mylistings/add)
# one of my listings (/mylistings/<id>)
# edit listing (/mylistings/<id>/edit)
# user dashboard details (/dashboard)
# edit dashboard details (/dashboard/edit)


@app.errorhandler(404)
def page_not_found(error):
    """Return 404 page on 404 error."""
    return render_template("errors/404.html"), 404

@app.errorhandler(403)
def page_not_found(error):
    """Return 403 error on 403 error."""
    return render_template("errors/403.html"), 403


# GET /index
# Returns the homepage
# Try it:
#   ; open http://localhost:5001/index
@app.route("/", methods=["GET"])
def get_index():
    connection = get_flask_database_connection(app)
    listing_repository = PropertyRepository(connection)
    listings = listing_repository.get()
    return render_template("index.html", listings=listings)

@app.route("/login", methods=["GET"])
def get_login_page():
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
        return redirect("/dashboard")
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
def get_user_dashboard() -> str:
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


@app.route("/profile/edit", methods=["GET"])
def show_edit_profile_page(id):
    connection = get_flask_database_connection(app)
    return render_template("user_details/edit_profile.html")

@app.route("/profile/edit", methods=["POST"])
def edit_profile_page(id):
    connection = get_flask_database_connection(app)
    return redirect("user_details/profile.html")

@app.route("/listing/<int:listing_id>")
def get_single_listing(listing_id: int) -> str:
    connection = get_flask_database_connection(app)
    listing_repository = PropertyRepository(connection)
    listing = listing_repository.find(listing_id)
    if listing:
        return render_template("listings/single_listing.html", listing=listing)
    return render_template("error/404.html"), 404

@app.route("/mylistings", methods=["GET"])
def show_my_listings():
    connection = get_flask_database_connection(app)
    return render_template("listings/my_listings.html")


@app.route("/mylistings/add", methods=["GET"])
def show_new_listing_page():
    return render_template("listings/add_listing.html")


@app.route("/mylistings/add", methods=["POST"])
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
        user_id = session.get["user_id"]
    )
    listing_id = property_repository.add(listing)
    if listing_id:
        return redirect(f"/listing/{listing_id}")
    return render_template("listings/add_listing.html")

# user id followed by listing id
@app.route("/mylistings/<int:property_id>", methods=["GET"])
def show_one_of_my_listings(id):
    connection = get_flask_database_connection(app)
    return render_template("listings/single_listing.html")

@app.route("/mylistings/<int:property_id>/edit", methods=["GET"])
def edit_one_of_my_listings(id):
    connection = get_flask_database_connection(app)
    return render_template("listings/edit_listing.html")

# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", 5001)))