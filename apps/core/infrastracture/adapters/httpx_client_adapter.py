import json

import httpx
from apps.core.domain.ports.http_client_port import HttpClientPort
import logging
from apps.core.exceptions import AppError, DomainValidationError, InfrastractureError

logger = logging.getLogger(__name__)


class HttpxClientAdapter(HttpClientPort):

    def __init__(self, base_url: str) -> None:
        self.base_url = base_url
        self.timeout = httpx.Timeout(30)
        self.client = httpx.Client(
            base_url=self.base_url,
            timeout=self.timeout,
            headers={"Content-Type": "application/json"},
        )

    def request(self, method: str, endpoint: str, **kwargs):
        try:
            url = f"{self.base_url}/{endpoint.lstrip("/")}"
            response = self.client.request(method=method, url=url, **kwargs)
            response.raise_for_status()
            return response.json()
        except json.JSONDecodeError as e:
            logger.info(f"Json decode error: {e}")
            raise DomainValidationError("JSON decode error") from e
        except httpx.TimeoutException:
            logger.info("AI Service timeout")
            raise InfrastractureError(message="AI Service timeout")
        except httpx.HTTPStatusError as e:
            logger.info(f"AI Service error: {e}")
            data = e.response.json()
            error = data["error"]
            raise AppError(message=error["message"])
        except httpx.RequestError as e:
            logger.info("AI Service request error")
            raise AppError(message="AI Service request error")
        except ValueError as e:
            logger.info(f"Invalid data received: {e}")
            raise AppError(message="Invalid data received from AI Service")

    def post(self, endpoint: str, data=None, json=None, **kwargs):
        return self.request(
            method="POST", endpoint=endpoint, data=data, json=json, **kwargs
        )

    def get(self, endpoint: str, params=None, **kwargs):
        return self.request(method="GET", endpoint=endpoint, params=params, **kwargs)

    def close(self):
        self.client.close()
