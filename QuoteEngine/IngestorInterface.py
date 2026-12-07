from abc import ABC, abstractmethod

from typing import List
from .QuoteModel import QuoteModel


class IngestorInterface(ABC):
    """Abstract Base Class for quote parsers."""
    allowed_extensions = []

    @classmethod
    def can_ingest(cls, path):
        """Check if a file path can be ingested.
        Arguments:
            path {str} -- the file path to be checked
        Returns:
            boolean -- check if the file extension is in allowed extensions.
        """
        ext = path.split('.')[-1]
        return ext in cls.allowed_extensions

    @classmethod
    @abstractmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Parse a file into quotes."""
        pass
