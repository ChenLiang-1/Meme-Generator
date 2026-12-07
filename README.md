## Motivational Meme Generator

A command line and web tool to generate customized or pre-installed memes using images and quotes.

Setting up and installation for Linux system

1. pip install -r requirements.txt
2. sudo apt-get install poppler-utils

Usage
Command-Line Interface (CLI)

Run from the terminal:

python3 meme.py --path "Your image folder" --body "Your quote body" --author "Your quote author"

Optional arguments:

--path If not provided, default image folder will be used

--body If not provided, default quote body will be used

--author Required when custom quote body is provided

Web Interface

Run from the terminal:

export FLASK\_APP=app.py

flask run --host 0.0.0.0 --port 3000 --reload

Quote Engine Module

This module parses quotes from different file formats into quote bodies and authors. The parsable formats include CSV, DOCX, TXT, PDF. Dependencies: pandas (CSV), python-docx (DOCX), subprocess and poppler-utils (PDF). Usage example:

from QuoteEngine.Ingestor import Ingestor

quotes=Ingestor.parse('./\_data/DogQuotes/DogQuotesDOCX.docx')

quote\_body = quotes\[0].body

quote\_author = quotes\[0].author

Meme Engine Module
This module generates meme images from a raw image and quotes.
Dependencies: Pillow (image manipulation). Usage example:

from MemeEngine import MemeEngine

meme = MemeEngine('./static')

path = meme.make\_meme(img, quote)

