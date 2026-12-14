import requests

from config import base_url


class LitemallAPI:
    def get_index(self):
        return requests.get(base_url + '/wx/home/index')
    def login(self,login_data):
        return requests.post(base_url + '/wx/auth/login',json=login_data)