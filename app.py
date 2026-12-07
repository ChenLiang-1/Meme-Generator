import random
import os

import requests
from flask import Flask, render_template, abort, request

from QuoteEngine.Ingestor import Ingestor
from MemeEngine.MemeEngine import MemeEngine

app = Flask(__name__)

meme = MemeEngine('./static')


def setup():
    """ Load all resources """

    os.makedirs('./tmp', exist_ok=True)
    os.makedirs('./static', exist_ok=True)

    quote_files = ['./_data/DogQuotes/DogQuotesTXT.txt',
                   './_data/DogQuotes/DogQuotesDOCX.docx',
                   './_data/DogQuotes/DogQuotesPDF.pdf',
                   './_data/DogQuotes/DogQuotesCSV.csv']

    quotes = []
    for quote_file in quote_files:
        quotes.extend(Ingestor.parse(quote_file))

    images_path = "./_data/photos/dog/"
    imgs = [os.path.join(images_path, f) for f in os.listdir(images_path)]

    return quotes, imgs


quotes, imgs = setup()


@app.route('/')
def meme_rand():
    """ Generate a random meme """
    for file in os.listdir('./static'):
        if file.endswith('.png'):
            os.remove(os.path.join('./static', file))
    img = random.choice(imgs)
    quote = random.choice(quotes)
    path = meme.make_meme(img, quote)
    return render_template('meme.html', path=path)


@app.route('/create', methods=['GET'])
def meme_form():
    """ User input for meme information """
    return render_template('meme_form.html')


@app.route('/create', methods=['POST'])
def meme_post():
    """ Create a user defined meme """
    image = request.form.get('image_url')
    body = request.form.get('body')
    author = request.form.get('author')

    if (body and not author):
        abort(400, description='Author is required when body is provided.')

    try:
        response = requests.get(image)
        response.raise_for_status()

        tmp = f'./tmp/{random.randint(0,100000000)}.png'
        with open(tmp, 'wb') as img:
            img.write(response.content)
        path = meme.make_meme(tmp, f'"{body}" - {author}')
        return render_template('meme.html', path=path)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


if __name__ == "__main__":
    app.run()
