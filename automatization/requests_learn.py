import requests
from bs4 import BeautifulSoup

url = 'https://google.com/search'
params = {'q': 'python', 'page': 1}
headers = {'User-Agent': 'MyCoolApp/1.0'}


response = requests.get(url, params=params, headers=headers)




soup = BeautifulSoup(response.text, 'html.parser')

print(soup.prettify())