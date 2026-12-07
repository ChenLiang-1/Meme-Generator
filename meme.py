import os
import random
import argparse

from QuoteEngine.Ingestor import Ingestor
from MemeEngine.MemeEngine import MemeEngine
from QuoteEngine.QuoteModel import QuoteModel


def generate_meme(path=None, body=None, author=None):
    """ Generate a meme given an path and a quote
    Arguments: path {str} -- Path to input image.
          body {str} -- Quote text.
          author {str} -- Quote author.
    Returns: new_path {str} -- Path to output image.
    """

    os.makedirs('./tmp', exist_ok=True)

    if path is None:
        images = "./_data/photos/dog/"
        imgs = []
        for root, dirs, files in os.walk(images):
            imgs = [os.path.join(root, name) for name in files]

        img = random.choice(imgs)
    else:
        img = path

    if body is None:
        quote_files = ['./_data/DogQuotes/DogQuotesTXT.txt',
                       './_data/DogQuotes/DogQuotesDOCX.docx',
                       './_data/DogQuotes/DogQuotesPDF.pdf',
                       './_data/DogQuotes/DogQuotesCSV.csv']
        quotes = []
        for f in quote_files:
            quotes.extend(Ingestor.parse(f))

        quote = random.choice(quotes)
    else:
        if author is None:
            raise Exception('Author Required if Body is Used')
        quote = QuoteModel(body, author)

    meme = MemeEngine('./tmp')
    new_path = meme.make_meme(img, quote)
    return new_path

    
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a meme.")
    parser.add_argument('--path', type=str)
    parser.add_argument('--body', type=str)
    parser.add_argument('--author', type=str)
    args = parser.parse_args()
    print('All arguments: ', generate_meme(args.path, args.body, args.author))
    print('No argument: ', generate_meme())
