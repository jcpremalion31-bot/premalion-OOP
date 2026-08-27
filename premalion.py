class Book:
    total_books = 0

    def __init__(self, title, isbn):
        self.title = title
        self._isbn = isbn
        Book.total_books += 1

    @property

    def isbn(self):
        return self._isbn  

    def display_info(self):
        print(f"Book Title: {self.title}")
        print(f"Book ISBN:  {self.isbn}")

book = Book("Python Programming", "9781234567890")

book.display_info()

print(f"\nTotal number of books: {Book.total_books}")