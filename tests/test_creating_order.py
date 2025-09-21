import pytest
import allure
import requests
from data import Url
from generators import generate_random_credentials_for_order

class TestCreatingOrder:
    COLORS = [
    [],
    ['BLACK'], 
    ['GREY'], 
    ['BLACK', 'GREY']
]
    @pytest.mark.parametrize("colors", COLORS)
    @allure.title('Успешный запрос на создание заказа')
    def test_successful_creating_order(self,colors):
        with allure.step('Генерация случайных данных для заказа'):
            order_data = generate_random_credentials_for_order()                           
            order_data['colors'] = colors

        with allure.step('Отправка запроса на создание заказа'):
            response = requests.post(f'{Url.BASE_URL}{Url.Creating_order_URL}', json=order_data)

            assert response.status_code == 201
            response_data = response.json()
            assert 'track' in response_data
            assert isinstance(response_data['track'], int)