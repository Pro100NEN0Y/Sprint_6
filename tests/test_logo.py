import allure
from urls import Urls
from pages.main_page import MainPage

@allure.suite("Тестирование переходов по логотипам")
class TestLogo:

    @allure.sub_suite("Проверка логотипа Самоката")
    def test_click_logo_scooter_opens_main_page(self, driver):
        main_page = MainPage(driver)
        
        # 1. Открываем главную страницу Самоката через константу
        main_page.open_url(Urls.MAIN_PAGE_URL)
        
        # 2. Кликаем по кнопке «Заказать» вверху
        main_page.click_order_button(main_page.TOP_ORDER_BUTTON)
        
        # 3. Кликаем по логотипу «Самокат»
        main_page.click_to_element(main_page.LOGO_SCOOTER)
        
        # 4. Получаем текущий URL
        current_url = main_page.get_current_url()
        
        # 5. Проверяем соответствие URL ожидаемому результату из констант
        assert current_url == Urls.MAIN_PAGE_URL
        