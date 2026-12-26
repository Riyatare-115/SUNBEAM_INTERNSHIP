#Q10.Create a class Book with title and author.Add a method to display book details

class book:
    def __init__(self, book_name: str, author: str):
        self.book_name =book_name
        self.author= author

    def display_book(self):
        print(f"book_name: {self.book_name}")
        print(f"author: {self.author}")

p1 = book("harry potter", "j.k.rowling")
p1.display_book()