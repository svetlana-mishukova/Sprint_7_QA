import pytest
import allure
import requests
from data import Url
from generators import generate_random_credentials

class TestCreatingCourier:
    @allure.title('Успешный запрос на создание курьера')
    def test_successful_creating_courier(self, generate_creating_courier):
        with allure.step('Создание курьера'):
            courier = generate_creating_courier
            assert courier['response'].status_code == 201
            response_data = courier['response'].json()
            assert response_data == {"ok": True}
                        
    @allure.title('При создании двух одинаковых курьеров, запрос возвращает ошибку')
    def test_creating_two_identical_couriersr(self, generate_creating_courier):
        with allure.step('Создание курьера'):
            courier = generate_creating_courier
        with allure.step('Дублирование созданного курьера'):    
            duplicate_payload = courier['payload_creating'].copy()   
            duplicate_response = requests.post(f'{Url.BASE_URL}{Url.Creating_courier_URL}',json=duplicate_payload)
            assert duplicate_response.status_code == 409
            response_data = duplicate_response.json()
            assert 'message' in response_data
            assert 'логин уже используется' in response_data['message']

    @allure.title('Если одно из обязательных полей не заполнено при создании курьера, запрос возвращает ошибку')
    @pytest.mark.parametrize('field, value', [('login', None),  ('password', None)])
    def test_field_missing(self, field, value):        
        with allure.step('Генерирование рандомных данных'):
            random_login, random_password = generate_random_credentials()
        with allure.step('Создание payload с валидными данными'):
            payload = {'login': random_login, 'password': random_password}
            payload[field] = value
        with allure.step('Отправление запроса на создание курьера, при незаполнении одного из обязательных полей'):
            response = requests.post(f'{Url.BASE_URL}{Url.Creating_courier_URL}', json=payload)
            assert response.status_code == 400
            response_data = response.json()
            assert 'message' in response_data
            assert 'Недостаточно данных для создания учетной записи' in response_data['message']
      


