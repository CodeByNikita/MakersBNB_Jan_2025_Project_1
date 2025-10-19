import functools
import os
from pathlib import Path

from flask import Flask, redirect, render_template, request, session, url_for, flash
from werkzeug.utils import secure_filename

from lib.availability_repository import AvailabilityRepository
from lib.booking import Booking
from lib.booking_repository import BookingRepository
from lib.database_connection import get_flask_database_connection
from lib.property import Property
from lib.property_repository import PropertyRepository
from lib.user import User
from lib.user_repository import UserRepository

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-key-please-change-in-production')
ALLOWED_EXTENSIONS = {"jpg", "jpeg", "webp", "avif", "png"}
UPLOAD_FOLDER = "static/uploads/"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

"""
/homepage       (get listings)
/signup         (create users)
/login          ()
/dashboard      (find user details, update user details, delete user details, get user listings)
/listing/id     (find listing / update / delete / add availability / delete availability)
/listing/add    (Create listings)
"""


def login_required(func):
    @functools.wraps(func)
    def secure_function(*args, **kwargs):
        user_id = session.get("user_id")
        if not user_id:
            return redirect(url_for("get_login", next=request.url)), 307
        return func(*args, **kwargs)

    return secure_function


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
    location_query = request.args.get("location", "").strip()

    if location_query:
        # Filter listings by location
        all_listings = listing_repository.get()
        listings = [
            listing for listing in all_listings
            if location_query.lower() in listing.location.lower()
        ]
    else:
        listings = listing_repository.get()

    return render_template("index.html", listings=listings)


@app.route("/signup", methods=["GET"])
def get_signup():
    return render_template("user_details/signup.html")


@app.route("/signup", methods=["POST"])
def submit_signup():
    connection = get_flask_database_connection(app)
    user_repository = UserRepository(connection)
    user = User(
        None,
        request.form["username"],
        request.form["email"],
        request.form["phone_number"],
        request.form["password"],
    )
    new_user = user_repository.add(user)
    if new_user:
        session["user_id"] = new_user
        flash("Account created successfully! Welcome to MakersBnB.", "success")
        return redirect(url_for("get_dashboard"))
    flash("Failed to create account. Username or email may already exist.", "error")
    return render_template("user_details/signup.html")


@app.route("/login", methods=["GET"])
def get_login():
    user_id = session.get("user_id")
    if user_id:
        return redirect(url_for("get_dashboard")), 301
    return render_template("user_details/login.html")


@app.route("/login", methods=["POST"])
def submit_login():
    connection = get_flask_database_connection(app)
    user_repository = UserRepository(connection)
    username: str = request.form["username"]
    password: str = request.form["password"]
    next_url = request.form.get("next")
    user_id = user_repository.check_user_exists(username, password)
    if user_id:
        session["user_id"] = user_id
        flash(f"Welcome back, {username}!", "success")
        if next_url:
            return redirect(next_url)
        return redirect(url_for("get_dashboard"))
    flash("Invalid username or password. Please try again.", "error")
    return render_template("user_details/login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out successfully.", "info")
    return redirect(url_for("get_index"))


@app.route("/dashboard", methods=["GET"])
@login_required
def get_dashboard() -> str:
    connection = get_flask_database_connection(app)
    user_repository = UserRepository(connection)
    user_id = session.get("user_id")

    # Handle old session format (dict instead of int)
    if isinstance(user_id, dict):
        session.clear()
        flash("Your session has expired. Please log in again.", "info")
        return redirect(url_for("get_login"))

    if user_id:
        user = user_repository.find(user_id)
        if user:
            property_repository = PropertyRepository(connection)
            listings = property_repository.find_by_user(user_id)
            return render_template(
                "user_details/dashboard.html",
                user=user,
                listings=listings,
            )
    return render_template("404.html"), 404


@app.route("/listing/<int:listing_id>")
def get_single_listing(listing_id: int) -> str:
    connection = get_flask_database_connection(app)
    listing_repository = PropertyRepository(connection)
    listing = listing_repository.find(listing_id)
    if listing:
        user_repository = UserRepository(connection)
        user = user_repository.find(listing.user_id)
        availability_repository = AvailabilityRepository(connection)
        availabilities = availability_repository.get_by_property_id(listing_id)
        return render_template(
            "listings/single_listing.html",
            listing=listing,
            availabilities=availabilities,
            user=user,
        )
    return render_template("errors/404.html"), 404


@app.route("/listing/add", methods=["GET"])
@login_required
def get_new_listing():
    return render_template("listings/add_listing.html")


@app.route("/listing/add", methods=["POST"])
@login_required
def submit_new_listing() -> str:
    connection = get_flask_database_connection(app)
    property_repository = PropertyRepository(connection)
    user_id = (session.get("user_id"),)
    file = request.files["image"]
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
    listing = Property(
        None,
        request.form["name"],
        request.form["price"],
        request.form["description"],
        request.form["location"],
        filename,
        user_id[0],
        int(request.form.get("bedrooms", 1)),
        int(request.form.get("bathrooms", 1)),
        int(request.form.get("max_guests", 2)),
    )
    listing_id = property_repository.add(listing)
    if listing_id and filename:
        if Path(app.config["UPLOAD_FOLDER"]).exists():
            file.save(Path(app.config["UPLOAD_FOLDER"], filename))
        flash("Listing created successfully!", "success")
        return redirect(f"/listing/{listing_id}")
    flash("Failed to create listing. Please try again.", "error")
    return render_template("listings/add_listing.html")


@app.route("/listing/<int:listing_id>/book", methods=["POST"])
@login_required
def create_booking(listing_id: int):
    connection = get_flask_database_connection(app)
    booking_repository = BookingRepository(connection)
    user_id = session.get("user_id")

    start_date = request.form["start_date"]
    end_date = request.form["end_date"]

    booking = Booking(
        None,
        start_date,
        end_date,
        listing_id,
        user_id,
    )

    booking_id = booking_repository.add(booking)
    if booking_id:
        flash("Booking request submitted successfully! The host will review your request.", "success")
        return redirect(url_for("get_dashboard"))

    flash("Failed to create booking. Please try again.", "error")
    return redirect(url_for("get_single_listing", listing_id=listing_id))


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", 5001)))
