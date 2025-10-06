import os, pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope='session')
def base_url():
    # Change to your deployed URL if testing production
    return os.environ.get('BASE_URL', 'http://127.0.0.1:5000')

@pytest.fixture(scope='session')
def driver():
    chrome_options = Options()
    chrome_options.add_argument('--headless=new')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    driver = webdriver.Chrome(options=chrome_options)
    yield driver
    driver.quit()
