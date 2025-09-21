import pytest
import allure
import requests
from data import Url
from generators import generate_random_credentials

class TestCreatingCourier:
    @allure.title('Успешный запрос на авторизацию курьера')
    def test_successful_login_courier(self, generate_login_courier):
        with allure.step('Создание и авторизация курьера'):
            courier = generate_login_courier  
            login_response = courier['login_response']
            assert login_response.status_code == 200
            response_data = login_response.json()
            assert 'id' in response_data
            assert response_data['id'] == courier['login_response'].json().get('id')


    @allure.title('Если одно из обязательных полей не заполнено при авторизации курьера, запрос возвращает ошибку')
    @pytest.mark.parametrize('field, value', [('login', None),  ('password', None)])
    def test_field_missing_login(self, field, value):     
        with allure.step('Генерирование рандомных данных'):
            random_login, random_password = generate_random_credentials()
        with allure.step('Создание payload с данными'):
            payload = {'login': random_login, 'password': random_password}
            payload[field] = value
        with allure.step('Отправление запроса на авторизацию курьера, при незаполнении одного из обязательных полей'):
            response = requests.post(f'{Url.BASE_URL}{Url.Creating_courier_URL}', json=payload)
            assert response.status_code == 400
            assert response.json() == {'message':  'Недостаточно данных для входа'}


    @allure.title('Если неправильно указать логин или пароль при авторизации, запрос возвращает ошибку')
    def test_data_incorrectly_indicated(self, generate_login_courier):
        with allure.step('Создание и авторизация курьера'):
            courier = generate_login_courier
        with allure.step('Проверка с неверным логином'):
            response = requests.post(f'{Url.BASE_URL}{Url.Courier_login_URL}', json={'login': 'wrong_login', 'password': courier['password']})
            assert response.status_code == 404
            response_data = response.json()
            assert 'message' in response_data
            assert response_data['message'] == 'Учетная запись не найдена'
            assert 'code' in response_data
            assert response_data['code'] == 404
        with allure.step('Проверка с неверным паролем'):
            response = requests.post(f'{Url.BASE_URL}{Url.Courier_login_URL}', json={'login': courier['login'], 'password': 'wrong_password'})
            assert response.status_code == 404
            response_data = response.json()
            assert 'message' in response_data
            assert response_data['message'] == 'Учетная запись не найдена'
            assert 'code' in response_data
            assert response_data['code'] == 404

    @allure.title('Если авторизоваться под несуществующим пользователем, запрос возвращает ошибку')
    def test_nonexistent_user(self):
        with allure.step('Генерирование рандомных данных'):
            random_login, random_password = generate_random_credentials()
        with allure.step('Попытка авторизации несуществующего пользователя'):    
            response = requests.post(f'{Url.BASE_URL}{Url.Courier_login_URL}',json={'login': random_login, 'password': random_password})
            assert response.status_code == 404
            response_data = response.json()
            assert 'message' in response_data
            assert 'Учетная запись не найдена' in response_data['message']
