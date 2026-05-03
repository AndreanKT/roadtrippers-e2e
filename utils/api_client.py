from utils.base_api import BaseAPI
from utils.endpoints import USER_ID


class ApiClient(BaseAPI):
    def get_trips(self, params=None):
        return self.get(f"/api/v2/users/{USER_ID}/trips", params)

    def get_user_trips(self, user_id, params=None):
        return self.get(f"/api/v2/users/{user_id}/trips", params)