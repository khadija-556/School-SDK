from school_sdk import Examppm
import requests
account = Examppm("juhairfahmid@gmail.com", "1234")
account_data = account.get_accounts_info()
bank_account = 0
mfs_account = 0
for type in account_data["data"]:
    if type['type'] == "bank":
        bank_account += 1
    elif type['type'] == "mfs":
        mfs_account += 1
print(f"Total bank account {bank_account} Total mfs account {mfs_account}")
# print(account_data)
# import requests
# url = "https://api.exsppm.com/api/v1/login"
# credentials = {
#     "email": "juhairfahmid@gmail.com",
#     "password": "1234"
# }
# response = requests.post(url, json=credentials)
# login_data = response.json()
# print(login_data)
# token = login_data['data']['sppm_access_token']
# print(token)
# # # account data recive
# account_url = "https://api.exsppm.com/api/v1/accounts"
# headers = {
#     "Authorization": f"Bearer {token}"
# }
# account = requests.get(account_url, headers=headers)
# account_reponse = account.json()
# print(account_reponse)
# bank_account = 0
# mfs_account = 0
# for type in account_reponse['data']:
#     print(type)
# if type['type'] == "bank":
#     bank_account += 1
# elif type['type'] == 'mfs':
#     mfs_account += 1
# print(f"""Total Bank Account = {bank_account}
# Total MFS Account = {mfs_account}""")