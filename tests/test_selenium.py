import os
import sys
import threading
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Allow pytest to find app.py from the main project folder
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import app


def run_flask_app():
    app.run(port=5001, use_reloader=False)


def test_add_task_with_selenium():
    server_thread = threading.Thread(target=run_flask_app)
    server_thread.daemon = True
    server_thread.start()

    time.sleep(2)

    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=chrome_options)

    try:
        driver.get("http://127.0.0.1:5001")

        task_input = driver.find_element(By.ID, "task-input")
        task_input.send_keys("Submit software engineering project")

        form = driver.find_element(By.TAG_NAME, "form")
        form.submit()

        WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(
                (By.TAG_NAME, "body"),
                "Submit software engineering project"
            )
        )

        assert "Submit software engineering project" in driver.page_source

    finally:
        driver.quit()