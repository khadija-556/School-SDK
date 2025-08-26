import requests
from datetime import datetime, timedelta
class Examppm:
    def __init__(self, email, password):
        self.token = None
        self.token_expires = None
        self.credencial = {
            "email": email,
            "password": password,
        }
        self.bank_account = 0
        self.cookies = None
        self.login_url = "https://api.exsppm.com/api/v1/login"
        self.export_url = "https://api.exsppm.com/api/v1/export-user"
        self.user_url = "https://api.exsppm.com/api/v1/user"
        self.account_url = "https://api.exsppm.com/api/v1/accounts"
        self.home = "https://api.exsppm.com/api/v1/home"
 
    def login(self):
        login_resonse = requests.post(self.login_url, json=self.credencial)
        self.token_expires = datetime.now() + timedelta(hours=24)
        self.token = login_resonse.json()['data']['sppm_access_token']
        self.cookies = {
            "sppm_access_token": self.token
        }
        return self.token, self.token_expires
    def check_token(self):
        if self.token is None or datetime.now() > self.token_expires:
            self.login()
    def get_export_url(self):
        self.check_token()
        file_url = requests.get(self.export_url, cookies=self.cookies)
        return file_url.json()["data"]["file_url"]
    
    def get_user_info(self):
        self.check_token()
        user_info = requests.get(self.user_url, cookies=self.cookies)
        return user_info.json()["data"]
    
    def get_accounts_info(self):
        self.check_token()
        account_response = requests.get(self.account_url, cookies=self.cookies)
        return account_response.json()
    
    def get_homepage_info(self):
        self.check_token()
        hompepage_response = requests.get(self.home,cookies=self.cookies)
        return hompepage_response.json()
