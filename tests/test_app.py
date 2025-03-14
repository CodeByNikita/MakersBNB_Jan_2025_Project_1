from playwright.sync_api import expect


def test_get_index(page, test_web_address) -> None:
    """
    We can render the index page
    """
    page.goto(f"http://{test_web_address}/")
    p_tag = page.locator("p")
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


def test_get_add_listing_page(page, test_web_address) -> None:
    """
    We can render the /mylistings/add page
    """
    page.goto(f"http://{test_web_address}/mylistings/add")
    expect(page.get_by_role("heading", name="Add a listing")).to_be_visible()


def test_submit_add_listing_page(page, test_web_address) -> None:
    """
    We can submit the /mylistings/add page
    """
    page.goto(f"http://{test_web_address}/mylistings/add")
    page.get_by_placeholder("Name").fill("Example Property")
    page.get_by_placeholder("Description").fill("A beautiful cottage by the sea.")
    page.get_by_placeholder("Location").fill("Marseille")
    with page.expect_file_chooser() as fc_info:
        page.locator('[name="image"]').click()
    file_chooser = fc_info.value
    file_chooser.set_files("tests/200.jpeg")
    page.get_by_placeholder("100.00").fill("200")
    page.get_by_role("button", name="Add property").click()
    expect(page).to_have_url(f"http://{test_web_address}/mylistings")

    
def test_get_error(page, test_web_address):
    """
    Test that we get a 404 error on nonexistant pages
    """
    page.goto(f"http://{test_web_address}/asdfasdafdasfafs")
    expect(page.get_by_role("heading", name="Error 404 - File not found")).to_be_visible()

def test_get_sign_up_page(page, test_web_address) -> None:
    """
    We can render the /signup page
    """
    page.goto(f"http://{test_web_address}/signup")
    expect(page.get_by_role("heading", name="Sign up")).to_be_visible()


def test_submit_valid_sign_up_page(page, test_web_address) -> None:
    """
    We can submit the /signup page
    """
    page.goto(f"http://{test_web_address}/signup")
    page.get_by_placeholder("Username").fill("Example")
    page.get_by_placeholder("example@example.com").fill("test@example.com")
    page.get_by_placeholder("password").fill("password123!")
    page.get_by_placeholder("07123456789").fill("07123456789")
    page.get_by_role("button").click()
    expect(page).to_have_url(f"http://{test_web_address}/dashboard")


def test_submit_invalid_sign_up_page(page, test_web_address) -> None:
    """
    We can submit the /signup page
    """
    page.goto(f"http://{test_web_address}/signup")
    page.get_by_placeholder("Username").fill("     ")
    page.get_by_placeholder("example@example.com").fill("test@example.com")
    page.get_by_placeholder("password").fill("password123!")
    page.get_by_placeholder("07123456789").fill("07123456789")
    page.get_by_role("button").click()
    expect(page).to_have_url(f"http://{test_web_address}/signup")
