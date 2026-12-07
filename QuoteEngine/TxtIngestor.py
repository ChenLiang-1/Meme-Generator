from typing import List

from .IngestorInterface import IngestorInterface
from .QuoteModel import QuoteModel


class TxtIngestor(IngestorInterface):
    """Parse quotes from TXT files"""
    allowed_extensions = ['txt']

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Extract quotes from TXT files.
        Arguments:
            path {str} -- the path to the TXT file
        Returns:
            List[QuoteModel] -- list of parsed quotes
        """
        if not cls.can_ingest(path):
            raise Exception('cannot ingest exception')
        quotes = []
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                parse = line.strip().split('-')
                new_quote = QuoteModel(parse[0], parse[1])
                quotes.append(new_quote)

        return quotes
