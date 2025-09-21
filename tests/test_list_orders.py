import pytest
import allure
import requests
from data import Url
from generators import generate_random_credentials_for_order

class TestListOrder:
    @allure.title('Получение списка заказов')
    def test_list_orders(self):
        with allure.step('Генерация случайных данных'):
            order_data = generate_random_credentials_for_order()

        with allure.step('Отправка запроса на создание заказа'):    
            create_response = requests.post(f'{Url.BASE_URL}{Url.Creating_order_URL}', json=order_data)
            
        with allure.step('Отправка запроса на получение списка заказа'):
            list_response = requests.get(f'{Url.BASE_URL}{Url.List_orders_URL}')
            
            assert list_response.status_code == 200
            orders = list_response.json()
            assert isinstance(orders, dict)  


           