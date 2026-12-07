from typing import List
import docx

from .IngestorInterface import IngestorInterface
from .QuoteModel import QuoteModel


class DocxIngestor(IngestorInterface):
    """Parse quotes from Docx files"""
    allowed_extensions = ['docx']

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Extract quotes from Docx files.
        Arguments:
            path {str} -- the path to the Docx file
        Returns:
            List[QuoteModel] -- list of parsed quotes
        """
        if not cls.can_ingest(path):
            raise Exception('cannot ingest exception')

        quotes = []
        doc = docx.Document(path)

        for para in doc.paragraphs:
            if para.text != "":
                parse = para.text.split('-')
                new_quote = QuoteModel(parse[0].replace('"', ''), parse[1])
                quotes.append(new_quote)

        return quotes
