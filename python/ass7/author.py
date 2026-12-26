#Q12.Create a class Author with name.Create a class Bookthat has an Author object.Display book and author details


class Author:
    def __init__(self, name):
        self.name = name

    def display_author(self):
        print("Author Name:", self.name)


class Book:
    def __init__(self, book_name, author):
        self.book_name = book_name
        self.author = author

    def display_book(self):
        print("Book Name:", self.book_name)
        self.author.display_author()


# Creating Author object
a1 = Author("R. K. Narayan")

# Creating Book object
b1 = Book("Malgudi Days", a1)

b1.display_book()