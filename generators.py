import random
import string
from datetime import datetime, timedelta

def generate_random_credentials(): 
    random_login = ''.join(random.choices(string.ascii_lowercase, k=10))
    random_password = ''.join(random.choices(string.ascii_lowercase, k=10))
    return random_login, random_password

def generate_random_credentials_for_order(): 
    random_login = ''.join(random.choices(string.ascii_lowercase, k=10))
    random_password = ''.join(random.choices(string.ascii_lowercase, k=10))
    first_name = ''.join(random.choices(string.ascii_lowercase, k=5))
    last_name = ''.join(random.choices(string.ascii_lowercase, k=5))
    address = ''.join(random.choices(string.ascii_lowercase, k=5))
    metro_station = random.randint(1, 10)  
    phone = random.randint(10000000000, 99999999999)
    rent_time = random.randint(1, 7)
    delivery_date = datetime.now() + timedelta(days=random.randint(1, 30))
    formatted_date = delivery_date.strftime('%Y-%m-%d')
    comment = ''.join(random.choices(string.ascii_lowercase, k=5))
    
    return {
        'random_login': random_login,
        'random_password': random_password,
        'address': address,  # Исправлено название ключа
        'firstName': first_name,
        'lastName': last_name,
        'metroStation': metro_station,
        'phone': phone,
        'rentTime': rent_time,
        'deliveryDate': formatted_date,
        'comment': comment
    }