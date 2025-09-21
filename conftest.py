import sys
sys.path.append('.')
import pytest
import string
import random
import requests
from data import Url

@pytest.fixture()
def generate_creating_courier():  #создание курьера
    login = ''.join(random.choices(string.ascii_lowercase, k=10))
    password = ''.join(random.choices(string.ascii_lowercase, k=10))
    first_name = ''.join(random.choices(string.ascii_lowercase, k=10))
    payload_creating = {'login': login, 'password': password, 'first_name': first_name}
    create_response = requests.post(f'{Url.BASE_URL}{Url.Creating_courier_URL}', json=payload_creating)
    courier_id = create_response.json().get('id')

    yield {
        'response': create_response,
        'payload_creating': payload_creating,
        'login': login,
        'password': password,
        'courier_id': courier_id
    }

    requests.delete(f'{Url.BASE_URL}{Url.Removing_courier_URL}{courier_id}')

@pytest.fixture()
def generate_login_courier():  #создание и авторизация курьера
    login = ''.join(random.choices(string.ascii_lowercase, k=10))
    password = ''.join(random.choices(string.ascii_lowercase, k=10))
    first_name = ''.join(random.choices(string.ascii_lowercase, k=10))
    payload_creating = {'login': login, 'password': password, 'first_name': first_name}
    create_response = requests.post(f'{Url.BASE_URL}{Url.Creating_courier_URL}', json=payload_creating)
    courier_id = create_response.json().get('id')
    payload_login = {'login': login, 'password': password}
    login_response = requests.post(f'{Url.BASE_URL}{Url.Courier_login_URL}', json=payload_login)
    
    
    

    yield {
        'payload_creating': payload_creating,
        'payload_login': payload_login,
        'login': login,
        'password': password,
        'courier_id': courier_id,
        'login_response': login_response
    }

    requests.delete(f'{Url.BASE_URL}{Url.Removing_courier_URL}{courier_id}')

