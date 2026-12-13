class Book:
    # Represents one library book
    def __init__(self, title, author, isbn, year, genre):
        # Store the book's data and set starting state
        self.title = title
        self.author = author
        self.isbn = isbn
        self.year = year
        self.genre = genre
        self.available = True
        self.borrower = None

    def get_status(self):
        # Return availability text
        if self.available:
            return "Available"
        return f"Checked out to {self.borrower}"

    def __str__(self):
        # Return a formatted one-line description (no print!)
        return (f"{self.isbn:<16}{self.title:<28}by {self.author:<22}"
                f"{self.year:<6}{self.genre:<16}{self.get_status()}")

    def check_out(self, patron_name):
        # Check out to a patron if available; return True/False
        if self.available:
            self.available = False
            self.borrower = patron_name
            return True
        return False

    def return_book(self):
        # Reset availability and return a confirmation string
        self.available = True
        self.borrower = None
        return f"'{self.title}' has been returned and is now available."
books = [
    Book("The Hobbit", "J.R.R. Tolkien", "9780007525492", 1937, "Fantasy"),
    Book("Dune", "Frank Herbert", "9780441172719", 1965, "Sci-Fi"),
    Book("Pride and Prejudice", "Jane Austen", "9780141439518", 1813, "Classic"),
]

print("Library collection:")
for book in books:
    print(book)

print("\nChecking out a book:")
books[0].check_out("Alex")
print(books[0])

print("\nReturning the book:")
print(books[0].return_book())
print(books[0])
print("\nTrying to check out the book twice:")
print(books[0].check_out("Alex"))  # True
print(books[0].check_out("Sam"))   # False—already checked out
# Create at least six books
collection = [
    Book("Dune", "Frank Herbert", "9780441013593", 1965, "Science Fiction"),
    Book("The Great Gatsby", "F. Scott Fitzgerald", "9780743273565", 1925, "Classic Fiction"),
    Book("Educated", "Tara Westover", "9780399590504", 2018, "Memoir"),
    Book("1984", "George Orwell", "9780451524935", 1949, "Dystopian Fiction"),
    Book("Pride and Prejudice", "Jane Austen", "9780141439518", 1813, "Classic Fiction"),
    Book("The Hobbit", "J.R.R. Tolkien", "9780547928227", 1937, "Fantasy"),
]

print("=== Full Collection ===")
for book in collection:
    print(book)

# Check out the first two books to separate patrons
for book, patron in zip(collection[:2], ["Jordan", "Priya"]):
    if book.check_out(patron):
        print(f"'{book.title}' checked out to {patron}.")
    else:
        print(f"'{book.title}' is already checked out.")

# Try checking out the first book again
if collection[0].check_out("Sam"):
    print(f"'{collection[0].title}' checked out to Sam.")
else:
    print(f"'{collection[0].title}' is already checked out.")

# Return the second book
print(collection[1].return_book())

print("=== Books Sorted by Title ===")
for book in sorted(collection, key=lambda b: b.title):
    print(book)

print("=== Available Books ===")
available_books = [book for book in collection if book.available]
for book in available_books:
    print(book)