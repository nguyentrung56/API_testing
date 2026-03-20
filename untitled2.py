import requests
import api_config
import request_config


def test_get_users():

    url = api_config.GET_URL
    headers = request_config.build_headers()

    response = requests.get(url, headers=headers)

    print("Status Code:", response.status_code)
    print("Response:", response.json())

    assert response.status_code == 200


test_get_users()
   