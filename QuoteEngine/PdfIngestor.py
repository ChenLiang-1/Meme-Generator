from typing import List
import subprocess

from .IngestorInterface import IngestorInterface
from .QuoteModel import QuoteModel


class PdfIngestor(IngestorInterface):
    """Parse quotes from PDF files"""
    allowed_extensions = ['pdf']

    @classmethod
    def parse(cls, path: str) -> List[QuoteModel]:
        """Extract quotes from PDF files.
        Arguments:
            path {str} -- the path to the PDF file
        Returns:
            List[QuoteModel] -- list of parsed quotes
        """
        if not cls.can_ingest(path):
            raise Exception('cannot ingest exception')

        try:
            p = subprocess.run(
                ['pdftotext', '-layout', path, '-'], stdout=subprocess.PIPE
            ).stdout.decode("utf-8").split('\n')
        except Exception:
            raise Exception('PDF processing failed')

        quotes = []
        for para in p:
            if para != "\x0c" and para != "":
                parse = para.split('-')
                new_quote = QuoteModel(parse[0].replace('"', ''), parse[1])
                quotes.append(new_quote)

        return quotes
