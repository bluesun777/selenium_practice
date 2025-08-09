import pytest
import time
import os
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager



BASE_URL = "https://opensource-demo.orangehrmlive.com/web"


@pytest.fixture(scope="function")
def driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()



def test_login_negativo_usuario_incorrecto(driver):
    url = BASE_URL
    driver.get(url)
    wait = WebDriverWait(driver, 10)

    username_input = wait.until(EC.presence_of_element_located((By.NAME, "username")))
    password_input = driver.find_element(By.NAME, "password")
    login_button = driver.find_element(By.CSS_SELECTOR, "button.orangehrm-login-button")

    username_input.send_keys("UsuarioInexistente")
    password_input.send_keys("contraseña")
    login_button.click()

    error_msg = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".oxd-alert-content-text")))
    assert "Invalid credentials" in error_msg.text


def test_login_camino_feliz(driver):
    url = BASE_URL
    login(driver)

def login(driver):
    driver.get(BASE_URL)
    wait = WebDriverWait(driver, 10)

    username_input = wait.until(EC.presence_of_element_located((By.NAME, "username")))
    password_input = driver.find_element(By.NAME, "password")
    login_button = driver.find_element(By.CSS_SELECTOR, "button.orangehrm-login-button")

    username_input.send_keys("Admin")
    password_input.send_keys("admin123")
    login_button.click()

    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "header .oxd-userdropdown-name")))

