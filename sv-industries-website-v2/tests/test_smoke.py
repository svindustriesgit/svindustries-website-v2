from .pages.home_page import HomePage

def test_home_loads(driver, base_url):
    page = HomePage(driver, base_url)
    page.open('/')
    assert page.is_loaded()
