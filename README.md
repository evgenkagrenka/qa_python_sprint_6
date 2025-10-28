# qa_python_sprint_6

В данном проекте созданы автотесты для сервиса Яндекс Самокат

### Тесты проверяют:

1. Раздел FAQ
2. Переход по лого
3. Оформление заказа

### Структура проекта:

- locators
    - main_page_locators.py (Локаторы главной страницы)
    - order_page_locators.py (Локаторы страницы оформления заказа)
- pages
    - base_page.py (Page object класс общий)
    - main_page.py (Page object для основной страницы)
    - order_page.py (Page object для страницы заказа)
- tests
    - test_faq.py (Тест раздела FAQ)
    - test_logos.py (Тест логотипа)
    - test_order.py (Тест оформления заказа)
- conftest.py (Используемые фикстуры)
- curl.py (Ссылки)
- data.py (Используемые данные)
- requirements.txt (Файл с внешними зависимостями)

### Запуск тестов:

- Установка зависимостей: pip3 install -r requirements.txt
- Запуск всех тестов: pytest tests/ -v --alluredir=allure-results
- Просмотр отчета: allure serve allure-results
- Запуск выбранного теста: pytest -v tests/"имя_выбранного_теста"