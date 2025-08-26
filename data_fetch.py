import requests
from datetime import datetime, timedelta
url = "https://api.exsppm.com/api/v1/login"
payload = {
    'email': "juhairfahmid@gmail.com",
    "password": "1234"
}
response = requests.post(url, json=payload)
response_data = response.json()
token = response_data['data']['sppm_access_token']
expired_at = datetime.now + timedelta(hours=24)
print("Acess Token : ", token)
cookies = {
    "sppm_access_token": token
}
url_user = "https://api.exsppm.com/api/v1/user"
response_user = requests.get(url_user, cookies=cookies)
print(response_user.json())
print(response.json())
