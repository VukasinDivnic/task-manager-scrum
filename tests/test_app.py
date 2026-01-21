from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time

def test_add_task():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    try:
        driver.get("http://127.0.0.1:5000")

        task_name = "Selenium test task"

        input_box = driver.find_element(By.NAME, "title")
        input_box.send_keys(task_name)

        add_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        add_button.click()

        time.sleep(1)

        page_text = driver.find_element(By.TAG_NAME, "body").text
        assert task_name in page_text

    finally:
        driver.quit()
