import pytest
from selenium import webdriver
from pages.main_page import MainPage


@pytest.fixture(scope="function")
def driver():
    """Фикстура для создания и закрытия браузера Firefox"""
    driver = webdriver.Firefox()
    main_page = MainPage(driver)
    main_page.open_main_page()
    driver.maximize_window()
    yield driver
    driver.quit()