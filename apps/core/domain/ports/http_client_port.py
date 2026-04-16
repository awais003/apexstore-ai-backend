from abc import ABC, abstractmethod


class HttpClientPort:

    @abstractmethod
    def request(self, method: str, endpoint: str, **kwargs):
        pass

    @abstractmethod
    def post(self, endpoint: str, data=None, json=None, **kwargs):
        pass

    @abstractmethod
    def get(self, endpoint: str, params=None, **kwargs):
        pass

    @abstractmethod
    def close(self):
        pass
