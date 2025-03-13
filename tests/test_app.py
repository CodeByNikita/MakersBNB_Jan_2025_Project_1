from playwright.sync_api import expect

# Tests for your routes go here

"""
We can render the index page
"""


def test_get_index(page, test_web_address):
    # We load a virtual browser and navigate to the /index page
    page.goto(f"http://{test_web_address}/")

    # We look at the <p> tag
    p_tag = page.locator("p")

    # We assert that it has the text "This is the homepage."
    expect(p_tag).to_have_text("No properties available")


def test_get_user_dashboard(page, test_web_address, db_connection) -> None:
    """
    Test that we can view a user's dashboard.

    When a user is logged in, they should be able to view their dashboard.
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/dashboard")
    expect(page.get_by_role("heading", name="Dashboard")).to_be_visible()


def test_can_not_view_other_users_dashboard(
    page, test_web_address, db_connection
) -> None:
    """
    Test that we can NOT view a user's dashboard.

    Users can NOT view other users dashboards.
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/dashboard")
    expect(page.get_by_role("heading", name="Error 403 - Forbidden")).to_be_visible()
