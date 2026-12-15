from selenium import webdriver
from selenium.webdriver.chrome.options import Options

print("Starting Selenium test...")

options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")

driver = webdriver.Chrome(options=options)

try:
    driver.get("http://localhost:8081")

    print("Website Title:", driver.title)

    assert driver.title.strip() != "", "Website title is empty"

    assert "Online Shopping Store" in driver.title

    print("SELENIUM TEST PASSED")

finally:
    driver.quit()
