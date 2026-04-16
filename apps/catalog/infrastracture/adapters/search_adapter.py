from django.conf import settings
from apps.catalog.domain.ports.search_port import SearchPort


class SearchAdapter(SearchPort):

    def search(self, query: str, limit: int = 5):
        pass
