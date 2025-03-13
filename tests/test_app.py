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


def test_get_error(page, test_web_address):
    """
    Test that we get a 404 error on nonexistant pages
    """
    page.goto(f"http://{test_web_address}/asdfasdafdasfafs")
    expect(page.get_by_role("heading", name="Error 404 - File not found")).to_be_visible()
