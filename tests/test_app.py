import pytest

from playwright.sync_api import expect


@pytest.mark.skip(reason="Database is seeded by pytest")
def test_get_index_no_listings(page, test_web_address) -> None:
    """
    We can render the index page and it does not have listings.
    """
    page.goto(f"http://{test_web_address}/")
    p_tag = page.locator("p")
    expect(p_tag).to_have_text("No properties available")


def test_get_index_with_listings(page, test_web_address, db_connection) -> None:
    """
    We can render the index page and it has listings.
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/")
    expect(page.get_by_text("Extravagant mansion")).to_be_visible()
    expect(page.get_by_text("Deluxe hotel")).to_be_visible()
    expect(page.get_by_role("heading", name="Cosy cottage")).to_be_visible()
    expect(page.get_by_role("heading", name="Extravagant mansion")).to_be_visible()
    expect(page.get_by_role("heading", name="Deluxe hotel")).to_be_visible()


def test_view_single_listing(page, test_web_address, db_connection) -> None:
    """
    Test that we can view a single listing.
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/listing/1")
    expect(page.get_by_role("heading", name="Cosy cottage")).to_be_visible()


def test_view_a_different_single_listing(page, test_web_address, db_connection) -> None:
    """
    Test that we can view a single listing.
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/listing/2")
    expect(page.get_by_role("heading", name="Extravagant mansion")).to_be_visible()


def test_view_an_invalid_singe_listing(page, test_web_address, db_connection) -> None:
    """
    Test that we get a 404 error when we view invalid listings.
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/listing/10120931893289173801280380912313")
    expect(
        page.get_by_role("heading", name="Error 404 - File not found")
    ).to_be_visible()


def test_can_not_view_other_users_dashboard(
    page,
    test_web_address,
    db_connection,
) -> None:
    """
    Test that we can NOT view a user's dashboard.

    Users can NOT view other users dashboards.
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/dashboard")
    expect(page.get_by_role("heading", name="Login")).to_be_visible()


def test_get_sign_up_page(page, test_web_address) -> None:
    """
    We can render the /signup page
    """
    page.goto(f"http://{test_web_address}/signup")
    expect(page.get_by_role("heading", name="Sign up")).to_be_visible()


def test_submit_invalid_sign_up_page(page, test_web_address) -> None:
    """
    We can submit the /signup page
    """
    page.goto(f"http://{test_web_address}/signup")
    page.get_by_placeholder("Username").fill("     ")
    page.get_by_placeholder("example@example.com").fill("test@example.com")
    page.get_by_placeholder("password").fill("password123!")
    page.get_by_placeholder("07123456789").fill("07123456789")
    page.get_by_role("button", name="Sign up", exact=True).click()
    expect(page).to_have_url(f"http://{test_web_address}/signup")


def test_submit_valid_sign_up_page(page, test_web_address, db_connection) -> None:
    """
    We can submit the /signup page
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/signup")
    page.get_by_placeholder("Username").fill("Example")
    page.get_by_placeholder("example@example.com").fill("test@example.com")
    page.get_by_placeholder("password").fill("password123!")
    page.get_by_placeholder("07123456789").fill("07123456789")
    page.locator("button", has_text="Sign up").click()
    expect(page).to_have_url(f"http://{test_web_address}/dashboard")


def test_get_login_page(page, test_web_address) -> None:
    """
    Test that the login page appears when we go to /login
    """
    page.goto(f"http://{test_web_address}/login")
    expect(page.get_by_role("heading", name="Login")).to_be_visible()
    expect(page.get_by_placeholder("Username")).to_be_visible()
    expect(page.get_by_placeholder("password")).to_be_visible()


def test_login_submit_invalid_username(page, test_web_address, db_connection) -> None:
    """
    Test that invalid logins are rejected.
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/login")
    expect(page.get_by_role("heading", name="Login")).to_be_visible()
    expect(page.get_by_placeholder("Username")).to_be_visible()
    expect(page.get_by_placeholder("password")).to_be_visible()
    page.get_by_placeholder("Username").fill("user_does_not_exist")
    page.get_by_placeholder("password").fill("password111")
    page.locator("button", has_text="Login").click()
    expect(page).to_have_url(f"http://{test_web_address}/login")


def test_login_submit_invalid_password(page, test_web_address, db_connection) -> None:
    """
    Test that invalid logins are rejected.
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/login")
    expect(page.get_by_role("heading", name="Login")).to_be_visible()
    expect(page.get_by_placeholder("Username")).to_be_visible()
    expect(page.get_by_placeholder("password")).to_be_visible()
    page.get_by_placeholder("Username").fill("user_one")
    page.get_by_placeholder("password").fill("this_is_incorrect")
    page.locator("button", has_text="Login").click()
    expect(page).to_have_url(f"http://{test_web_address}/login")


def test_login_submit_valid(page, test_web_address, db_connection) -> None:
    """
    Test that valid logins work.
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/login")
    expect(page.get_by_role("heading", name="Login")).to_be_visible()
    expect(page.get_by_placeholder("Username")).to_be_visible()
    expect(page.get_by_placeholder("password")).to_be_visible()
    page.get_by_placeholder("Username").fill("user_one")
    page.get_by_placeholder("password").fill("password111")
    page.locator("button", has_text="Login").click()
    expect(page).to_have_url(f"http://{test_web_address}/dashboard")


def test_get_add_listing_page(page, test_web_address, db_connection) -> None:
    """
    We can render the /listing/add page
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/login")
    page.get_by_placeholder("Username").fill("user_one")
    page.get_by_placeholder("password").fill("password111")
    page.locator("button", has_text="Login").click()
    expect(page).to_have_url(f"http://{test_web_address}/dashboard")
    page.goto(f"http://{test_web_address}/listing/add")
    expect(page).to_have_url(f"http://{test_web_address}/listing/add")


def test_submit_add_listing_page(page, test_web_address, db_connection) -> None:
    """
    We can submit to the /listing/add page
    """
    db_connection.seed("seeds/makersbnb.sql")
    page.goto(f"http://{test_web_address}/login")
    page.get_by_placeholder("Username").fill("user_one")
    page.get_by_placeholder("password").fill("password111")
    page.locator("button", has_text="Login").click()
    expect(page).to_have_url(f"http://{test_web_address}/dashboard")
    page.goto(f"http://{test_web_address}/listing/add")
    expect(page).to_have_url(f"http://{test_web_address}/listing/add")
    page.get_by_placeholder("Name").fill("Example Property")
    page.get_by_placeholder("Location").fill("Marseille")
    page.get_by_placeholder("Description").fill("A beautiful cottage by the sea.")
    page.get_by_placeholder("100.00").fill("200")
    with page.expect_file_chooser() as fc_info:
        page.locator('[name="image"]').click()
    file_chooser = fc_info.value
    file_chooser.set_files("tests/200.jpeg")
    page.get_by_role("button", name="Add property").click()
    expect(page).to_have_url(f"http://{test_web_address}/listing/4")


def test_get_error(page, test_web_address):
    """
    Test that we get a 404 error on nonexistant pages
    """
    page.goto(f"http://{test_web_address}/asdfasdafdasfafs")
    expect(
        page.get_by_role("heading", name="Error 404 - File not found")
    ).to_be_visible()
