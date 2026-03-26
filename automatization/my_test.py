from pprint import pprint
from api.api_client import APIClient

response = APIClient().get_posts()

pprint(response.json())

