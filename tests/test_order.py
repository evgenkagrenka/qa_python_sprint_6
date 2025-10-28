import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import User1, User2


class TestScooterOrderFlow:
    """Тестовый класс для проверки процесса заказа самоката"""

    @allure.title("Оформление заказа через верхнюю кнопку - Пользователь 1")
    def test_order_via_header_button_user1(self, driver):
        """Тестирование заказа через кнопку в хедере с данными User1"""
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open_main_page()
        main_page.accept_all_cookies()
        main_page.click_header_order_button()

        order_page.complete_scooter_order(User1)
        assert order_page.is_order_successfully_created()

    @allure.title("Оформление заказа через основную кнопку - Пользователь 2")
    def test_order_via_main_button_user2(self, driver):
        """Тестирование заказа через основную кнопку с данными User2"""
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open_main_page()
        main_page.accept_all_cookies()
        main_page.click_primary_order_button()

        order_page.complete_scooter_order(User2)
        assert order_page.is_order_successfully_created()

   