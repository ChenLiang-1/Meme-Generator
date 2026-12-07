from typing import List

from .IngestorInterface import IngestorInterface
from .QuoteModel import QuoteModel
from .DocxIngestor import DocxIngestor
from .CSVIngestor import CSVIngestor
from .TxtIngestor import TxtIngestor
from .PdfIngestor import PdfIngestor


class Ingestor(IngestorInterface):
    """Parse quotes from files of different formats."""
    ingestors = [DocxIngestor, CSVIngestor, TxtIngestor, PdfIngestor]

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Extract quotes from files.
        Arguments:
            path {str} -- the path to the file
        Returns:
            List[QuoteModel] -- list of parsed quotes
        """
        for ingestor in cls.ingestors:
            if ingestor.can_ingest(path):
                return ingestor.parse(path)
