import requests
from dataclasses import dataclass
from typing import Any, Dict, Optional
from urllib.parse import urljoin

from .config import Config

@dataclass
class ApiResponse:
    status_code: int
    json: Dict[str, Any]

class StellarApiClient:
    def __init__(self, base_url: str = Config.API_URL, timeout: int = 15):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _make_url(self, path: str) -> str:
        """Build URL deterministically.

        Some servers respond with 301/302 when a slash is missing/extra.
        requests can follow and change POST -> GET, leading to 405 + non-JSON.
        """
        base = self.base_url.rstrip("/") + "/"
        return urljoin(base, path.lstrip("/"))

    @staticmethod
    def _safe_json(r: requests.Response) -> Dict[str, Any]:
        try:
            return r.json()
        except ValueError:
            return {"raw": r.text}

    def post(self, path: str, json: Optional[Dict[str, Any]] = None, headers: Optional[Dict[str, str]] = None) -> ApiResponse:
        url = self._make_url(path)
        r = requests.post(url, json=json, headers=headers, timeout=self.timeout, allow_redirects=False)


        if r.status_code == 405 and not url.endswith("/"):
            r = requests.post(url + "/", json=json, headers=headers, timeout=self.timeout, allow_redirects=False)

        return ApiResponse(r.status_code, self._safe_json(r))

    def patch(self, path: str, json: Optional[Dict[str, Any]] = None, headers: Optional[Dict[str, str]] = None) -> ApiResponse:
        url = self._make_url(path)
        r = requests.patch(url, json=json, headers=headers, timeout=self.timeout, allow_redirects=False)

        if r.status_code == 405 and not url.endswith("/"):
            r = requests.patch(url + "/", json=json, headers=headers, timeout=self.timeout, allow_redirects=False)

        return ApiResponse(r.status_code, self._safe_json(r))

    def delete(self, path: str, headers: Optional[Dict[str, str]] = None) -> ApiResponse:
        url = self._make_url(path)
        r = requests.delete(url, headers=headers, timeout=self.timeout, allow_redirects=False)

        if r.status_code == 405 and not url.endswith("/"):
            r = requests.delete(url + "/", headers=headers, timeout=self.timeout, allow_redirects=False)

        return ApiResponse(r.status_code, self._safe_json(r))
