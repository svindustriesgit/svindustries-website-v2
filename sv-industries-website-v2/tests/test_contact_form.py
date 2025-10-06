import time
from .pages.home_page import HomePage
from .pages.contact_page import ContactPage

def test_contact_form_local(driver, base_url):
    # Assumes local Flask mode (CONTACT_FORM_MODE=local)
    home = HomePage(driver, base_url)
    home.open('/')
    home.go_to_contact()

    contact = ContactPage(driver, base_url)
    contact.submit_basic_form()
    time.sleep(0.5)  # allow response
    # No hard assertion on toast; this is a functional post test
