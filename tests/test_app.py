from playwright.sync_api import expect

# Tests for your routes go here

"""
We can render the index page
"""


def test_get_index(page, test_web_address):
    # We load a virtual browser and navigate to the /index page
    page.goto(f"http://{test_web_address}/")
    p_tag = page.locator("p")
    expect(p_tag).to_have_text("No properties available")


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
