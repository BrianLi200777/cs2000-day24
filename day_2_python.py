class Book:
    title : str
    author: str
    pages: int
def long_books(books: list[Book]) -> list[str]:
    '''filtering the list of books by getting those that are less than 300 pages, and also converting the olist into only a list of titles'''
  b1 = list(filter(lambda b: b.pages < 300, Book))
return list(map(lambda b: b.title, short_books))

def test_book() -> None:
    books_list = [book("1984", "George orwell", 400),
                  book("Hamlet", "Shakesspeare", 200)]
    assert(long_books(books_list)) == ["1984"]
