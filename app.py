import os
from flask import Flask, request, render_template, redirect
from lib.database_connection import get_flask_database_connection

# Create a new Flask app
app = Flask(__name__)

# == Your Routes Here ==

# MVP
# homepage (/)
# login (/login)
# create user (/signup)
# my listings (/mylistings)
# add new listing (/mylistings/add)
# one of my listings (/mylistings/<id>)
# edit listing (/mylistings/<id>/edit)
# profile details (/profile)
# edit profile details (/profile/edit)

# GET /index
# Returns the homepage
# Try it:
#   ; open http://localhost:5001/index
@app.route("/", methods=["GET"])
def get_index():
    connection = get_flask_database_connection(app)
    # connect to repository class, 
    return render_template("index.html")

@app.route("/login", methods=["GET"])
def get_login_page():
    connection = get_flask_database_connection(app)
    ...
    return render_template("user_details/login.html")

@app.route("/signup", methods=["GET"])
def get_signup_page():
    connection = get_flask_database_connection(app)
    ...
    return render_template("user_details/signup.html")

@app.route("/signup", methods=["POST"])
def signup():
    connection = get_flask_database_connection(app)
    # on successful sign up, user redirected to homepage
    return redirect("index.html")
    ...

@app.route("/profile/<int:id>", methods=["GET"])
def get_profile_page(id):
    connection = get_flask_database_connection(app)
    # profile = repository
    return render_template("user_details/profile.html")

@app.route("/profile/<int:id>/edit", methods=["GET"])
def show_edit_profile_page(id):
    connection = get_flask_database_connection(app)
    ...
    return render_template("user_details/edit_profile.html")

@app.route("/profile/<int:id>/edit", methods=["POST"])
def edit_profile_page(id):
    connection = get_flask_database_connection(app)
    ...
    return redirect("user_details/profile.html")

@app.route("/mylistings/<int:id>", methods=["GET"])
def show_my_listings(id):
    connection = get_flask_database_connection(app)
    ...
    return render_template("listings/my_listings.html")

@app.route("/mylistings/<int: user_id>/add", methods=["GET"])
def show_new_listing_page(id):
    connection = get_flask_database_connection(app)
    return render_template("listings/add_listing.html")

@app.route("/mylistings/<int: user_id>/add", methods=["POST"])
def submit_new_listing(id):
    connection = get_flask_database_connection(app)
    ...
    return redirect("listings/my_listings.html")

# user id followed by listing id
@app.route("/mylistings/<int:user_id>/<int:property_id>", methods=["GET"])
def show_one_of_my_listings(id):
    connection = get_flask_database_connection(app)
    ...
    return render_template("listings/single_listing.html")

@app.route("/mylistings/<int:id>/edit", methods=["GET"])
def edit_one_of_my_listings(id):
    connection = get_flask_database_connection(app)
    ...
    return render_template("listings/edit_listing.html")


# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", 5001)))