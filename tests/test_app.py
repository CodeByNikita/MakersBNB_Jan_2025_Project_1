from playwright.sync_api import expect

# Tests for your routes go here

def test_get_index(page, test_web_address):
    """
    We can render the index page
    """
    # We load a virtual browser and navigate to the /index page
    page.goto(f"http://{test_web_address}/")

    # We look at the <p> tag
    p_tag = page.locator("p")

    # We assert that it has the text "This is the homepage."
    expect(p_tag).to_have_text("No properties available")

def test_view_single_listing(page, test_web_address, db_connection) -> None:
    """
    Test that we can view a single listing.
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/listing/1")
    expect(page.get_by_role("heading", name="Cool Place1")).to_be_visible()

def test_view_a_different_single_listing(page, test_web_address, db_connection) -> None:
    """
    Test that we can view a single listing.
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/listing/2")
    expect(page.get_by_role("heading", name="Cool Place2")).to_be_visible()

def test_view_an_invalid_single_listing(page, test_web_address, db_connection) -> None:
    """
    Test that we get a 404 error when we view invalid listings.
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/listing/10120931893289173801280380912313")
    expect(page.get_by_role("heading", name="Error 404 - File not found")).to_be_visible()
