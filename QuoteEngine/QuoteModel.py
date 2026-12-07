class QuoteModel():
    """Quote structure"""

    def __init__(self, body, author):
        self.body = body
        self.author = author

    def __repr__(self):
        return f'"{self.body}" - {self.author}'


if __name__ == "__main__":
    model = QuoteModel("body", "author")
    print(repr(model) == '"body" - author')
