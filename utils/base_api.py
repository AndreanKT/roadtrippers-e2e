from utils.endpoints import BASE_URL
from utils.logger import get_logger


class BaseAPI:
    """Base API client — wraps Playwright's request context with logging.

    All HTTP methods log the request and response status automatically.
    Uses session cookies from auth.json via Playwright's page context.
    """

    def __init__(self, page):
        self.page = page
        self.base_url = BASE_URL
        self.headers = {"Accept": "application/json"}
        self.logger = get_logger(__name__)

    def get(self, endpoint, params=None):
        """Execute GET request. Builds query string from params dict."""
        url = f"{self.base_url}{endpoint}"
        if params:
            query = "&".join([f"{k}={v}" for k, v in params.items()])
            url = f"{url}?{query}"
        self.logger.info(f"GET {url}")
        response = self.page.request.get(url, headers=self.headers)
        self.logger.info(f"Response: {response.status}")
        return response

    def post(self, endpoint, data=None):
        """Execute POST request with optional JSON payload."""
        self.logger.info(f"POST {endpoint} | data: {data}")
        response = self.page.request.post(
            f"{self.base_url}{endpoint}",
            headers=self.headers,
            data=data
        )
        self.logger.info(f"Response: {response.status}")
        return response

    def put(self, endpoint, data=None):
        """Execute PUT request with optional JSON payload."""
        self.logger.info(f"PUT {endpoint} | data: {data}")
        response = self.page.request.put(
            f"{self.base_url}{endpoint}",
            headers=self.headers,
            data=data
        )
        self.logger.info(f"Response: {response.status}")
        return response

    def delete(self, endpoint):
        """Execute DELETE request."""
        self.logger.info(f"DELETE {endpoint}")
        response = self.page.request.delete(
            f"{self.base_url}{endpoint}",
            headers=self.headers
        )
        self.logger.info(f"Response: {response.status}")
        return response