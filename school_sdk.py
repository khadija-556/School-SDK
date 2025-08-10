import requests
from datetime import datetime, timedelta


class Examppm:
    def __init__(self,email,password):
        self.token = None
        self.token_expires = None
        self.credencial = {
            "email" : "email",
            "password" : "password"
        }
        self.coolies = None
        self.login_url = "https://api.exsppm.com/api/v1/login"
        self.export_url = "https://api.exsppm.com/api/v1/export-user"
        self.user_url = "https://api.exsppm.com/api/v1/user"

    def login(self):
        login_resonse = requests.post(self.login_url,json=self.credencial)
        self.token_expires = datetime.now + timedelta(hours=24)
        self.token = login_resonse.json()["data"]["sppm_access_token"]
        self.coolies = {
            "sppm_access_token": self.token
        }
        return self.token, self.token_expires
    
    def check_token(self):
        if self.token is None or datetime.now() > self.token_expires:
            self.login()

    def get_export_url(self):
        self.check_token()
        file_url = requests.get(self.export_url, cookies=self.cookie)
        return file_url.json()["data"]["file_url"]
    
    def get_user_info(self):
        self.check_token()
        user_info = requests.get(self.user_url, cookies=self.cookie)
        return user_info.json()["data"]


        




ssm = Examppm("juhairfahmid@gmail.com","1234")
print(ssm)





























# url = "https://api.exsppm.com/api/v1/login"
# payload = {
#     "email": "juhairfahmid@gmail.com",
#     "password": "1234"
# }

# cookies = {
#     "sppm_access_token": token
# }

# response = requests.post(url,json=payload)
# print(response.json())

