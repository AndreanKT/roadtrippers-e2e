from utils.base_api import BaseAPI
from utils.endpoints import USER_ID


class ApiClient(BaseAPI):
    def get_trips(self, params=None):
        """Fetch trips for the authenticated user"""
        return self.get(f"/api/v2/users/{USER_ID}/trips", params)

    def get_user_trips(self, user_id, params=None):
        """Fetch trips for a specific user ID — used for negative testing"""
        return self.get(f"/api/v2/users/{user_id}/trips", params)