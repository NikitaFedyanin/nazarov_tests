import requests


class API:
    api_save = "http://127.0.0.1:8080/quota/save"
    api_list_quot = "http://127.0.0.1:8080/list"
    api_del_quot = 'http://127.0.0.1:8080/quota/delete'

    def creating_quot(self, params):
        requests.post(self.api_save, json=params)


    def delete_quota(self,name:str):
        response = requests.get(self.api_list_quot).json()["result"]
        for i in response:
            if name == i['name'] :
                requests.post(self.api_del_quot, json={'quota_id': i['_id']})

api = API()
api.delete_quota('A')