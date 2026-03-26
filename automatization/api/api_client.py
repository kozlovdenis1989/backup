import requests
from urllib3.util import Retry
from requests.adapters import HTTPAdapter

class APIClient:
    def __init__(self):
        self.base_url = "https://jsonplaceholder.typicode.com"
        self.session = requests.Session()

        # 1. Настраиваем ПОВТОРЫ (Retries)
        # Если будет ошибка 10054 или таймаут, requests сам попробует еще раз
        retries = Retry(
            total=5, # пробуем 5 раз
            backoff_factor=1, # ждем 1, 2, 4, 8... секунд между попытками
            status_forcelist=[500, 502, 503, 504] # повторяем при этих ошибках
        )
        
        # Применяем настройки повторов к сессии
        adapter = HTTPAdapter(max_retries=retries)
        self.session.mount('https://', adapter)
        self.session.mount('http://', adapter)

    def get_post(self, post_id):
        # 2. Добавляем TIMEOUT (время ожидания ответа)
        # 5 секунд обычно хватает. Без этого запрос может висеть вечно
        return self.session.get(f"{self.base_url}/posts/{post_id}", timeout=5)
    
    def get_posts(self):
        response = requests.get(f'{self.base_url}/posts')
        return response