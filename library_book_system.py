# =============================================================================
# Library Book Management System
# -----------------------------------------------------------------------------
# Author      : Delite
# Course      : Programming Fundamentals (Python) - Week 6 Programming Assignment
# Date        : November 27, 2026
# Tier        : ADVANCED (includes all Base and Intermediate requirements)
#
# Description :
#   An object-oriented library system.
#   - Base:         Book class with __init__, __str__, check_out, return_book
#                   and get_status, plus a demo using a list of Book objects.
#   - Intermediate: EBook, AudioBook and ReferenceBook subclasses that inherit
#                   from Book, call super().__init__(), override methods, and a
#                   polymorphism demo over a mixed collection.
#   - Advanced:     Library class that manages the collection (add, remove,
#                   search, report) and saves/loads it from a CSV file, plus an
#                   interactive menu that runs until the user quits.
#
# How to run  : python library_book_system.py
#               The program runs the Base and Intermediate demos first, then
#               opens the interactive menu. On quit it saves to library.csv.
#
# -----------------------------------------------------------------------------
# TEST RESULTS (actual output recorded from running this file)
# -----------------------------------------------------------------------------
# BASE LEVEL
#  1. Print a newly created Book -> PASS
#     978-0441013593  Dune                           Frank Herbert           1965  Science Fiction   Available
#  2. check_out() on an available book -> PASS
#     returned True; available = False; borrower = 'Jordan'
#  3. check_out() on an already checked-out book -> PASS
#     returned False; available stays False; borrower stays 'Jordan'
#  4. return_book() on a checked-out book -> PASS
#     'Dune' has been returned and is now available.  (available = True, borrower = None)
#  5. Sorted display -> PASS
#     Atomic Habits, Dune, Educated, Sapiens, The Great Gatsby, To Kill a Mockingbird
#     (original list order unchanged after sorted())
#  6. Available filter -> PASS
#     After checking out 'The Great Gatsby', only available books are listed.
#
# INTERMEDIATE LEVEL
#  7. Check out an EBook twice -> PASS
#     active_downloads = 2; available stays True; status: Digital — 2 active download(s)
#  8. Check out a ReferenceBook -> PASS
#     printed: Reference books are for in-library use only and cannot be checked out.
#     returned False; no attributes changed
#  9. return_book() on a ReferenceBook -> PASS
#     Reference books do not need to be returned.  (no attributes changed)
# 10. print() on each type -> PASS (Book line + subclass line)
#     978-0132350884  Clean Code ...  Digital — available for download
#       [Format: EPUB | 1.2 MB]
#     978-0525633754  Becoming ...  Available
#       [Narrator: Michelle Obama | Duration: 19.0 hrs]
#     978-0226287058  The Chicago Manual of Style ...  In-Library Use Only (Edition 17)
#       [Reference — Edition 17 — In-Library Use Only]
# 11. get_listening_info() on a long AudioBook (19 hrs) -> PASS
#     Narrated by Michelle Obama. Listening time: 19.0 hours. (Long listen — plan accordingly!)
# 12. super().__init__() in each subclass -> PASS
#     title, author, isbn, year, genre, available, borrower exist on every subclass object
#
# ADVANCED LEVEL
# 13. Save 9 books to CSV, then reload -> PASS
#     saved = 9, loaded = 9, loaded again = 9 (no duplicates); types and fields match
# 14. Load a CSV with a checked-out Book -> PASS
#     'Dune' reloaded with available = False, borrower = 'Jordan'
# 15. Load a non-existent CSV -> PASS
#     Note: 'library.csv' was not found, so no saved catalog was loaded. ...
#     (collection unchanged)
# 16. generate_report() with one EBook -> PASS
#     eBooks : 1, and the EBook is not listed under Currently Checked Out
#     ============================================
#        LIBRARY REPORT: Riverside Public
#     ============================================
#     Total books in collection : 9
#     Available                 : 6
#     Checked out               : 2
#
#     --- Collection by Type ---
#     Print Books   : 6
#     eBooks        : 1
#     Audiobooks    : 1
#     Reference     : 1
#
#     --- Currently Checked Out ---
#       'Educated'                     ->  Priya
#       'Dune'                         ->  Jordan
#     ============================================
# 17. remove_book() with a valid ISBN -> PASS  (returned True; book gone)
# 18. remove_book() with a non-existent ISBN -> PASS  (returned False; unchanged)
# 19. Menu option [3] on a ReferenceBook -> PASS
#     Reference books are for in-library use only and cannot be checked out.
#     'The Chicago Manual of Style' could not be checked out (In-Library Use Only (Edition 17)).
# 20. Add an AudioBook via the menu, then save and reload -> PASS
#     CSV row: AudioBook,Project Hail Mary,Andy Weir,978-1234567890,2021,
#              Science Fiction,True,,Ray Porter,16.2
#     After restarting, it reloads as an AudioBook:
#       [Narrator: Ray Porter | Duration: 16.2 hrs]
# =============================================================================

import csv


# -----------------------------------------------------------------------------
# BASE LEVEL: Book class
# -----------------------------------------------------------------------------
class Book:
    """A single library book that knows its own data and status."""

    # Stores the five book details and starts the book as available.
    def __init__(self, title, author, isbn, year, genre):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.year = year
        self.genre = genre
        self.available = True
        self.borrower = None

    # Returns one aligned line with the book's details and current status.
    def __str__(self):
        return (f"{self.isbn:<16}{self.title:<30} {self.author:<24}"
                f"{self.year:>4}  {self.genre:<17} {self.get_status()}")

    # Checks the book out to a patron; returns True on success, False if taken.
    def check_out(self, patron_name):
        if self.available:
            self.available = False
            self.borrower = patron_name
            return True
        return False

    # Marks the book as returned and returns a confirmation message.
    def return_book(self):
        self.available = True
        self.borrower = None
        return f"'{self.title}' has been returned and is now available."

    # Returns "Available" or who the book is checked out to.
    def get_status(self):
        if self.available:
            return "Available"
        return f"Checked out to {self.borrower}"


# -----------------------------------------------------------------------------
# INTERMEDIATE LEVEL: subclasses of Book
# -----------------------------------------------------------------------------
class EBook(Book):
    """A digital book that many patrons can download at the same time."""

    # Sets the inherited Book fields, then the file format, size and downloads.
    def __init__(self, title, author, isbn, year, genre, file_format,
                 file_size_mb):
        super().__init__(title, author, isbn, year, genre)
        self.file_format = file_format
        self.file_size_mb = file_size_mb
        self.active_downloads = 0

    # Adds the EBook-specific format and size line under the Book line.
    def __str__(self):
        return (super().__str__()
                + f"\n  [Format: {self.file_format} | {self.file_size_mb:.1f} MB]")

    # Override: an EBook is never unavailable, so each checkout adds a download.
    def check_out(self, patron_name):
        self.active_downloads += 1
        return True

    # Override: ends one active download session instead of freeing a copy.
    def return_book(self):
        if self.active_downloads > 0:
            self.active_downloads -= 1
        return (f"Download session for '{self.title}' ended "
                f"({self.active_downloads} active download(s) left).")

    # Override: reports how many patrons are currently downloading the file.
    def get_status(self):
        if self.active_downloads == 0:
            return "Digital — available for download"
        return f"Digital — {self.active_downloads} active download(s)"

    # New method: returns a summary of the digital file details.
    def get_download_info(self):
        return (f"Format: {self.file_format} | Size: {self.file_size_mb:.1f} MB"
                f" | Downloads: {self.active_downloads}")


class AudioBook(Book):
    """A narrated book that checks out exactly like a print book."""

    # Sets the inherited Book fields, then the narrator and length in hours.
    def __init__(self, title, author, isbn, year, genre, narrator,
                 duration_hours):
        super().__init__(title, author, isbn, year, genre)
        self.narrator = narrator
        self.duration_hours = duration_hours

    # Adds the narrator and duration line under the Book line.
    def __str__(self):
        return (super().__str__()
                + f"\n  [Narrator: {self.narrator} | "
                  f"Duration: {self.duration_hours:.1f} hrs]")

    # New method: returns narrator and listening time, warning on long books.
    def get_listening_info(self):
        info = (f"Narrated by {self.narrator}. "
                f"Listening time: {self.duration_hours:.1f} hours.")
        if self.duration_hours > 10:
            info += " (Long listen — plan accordingly!)"
        return info


class ReferenceBook(Book):
    """A book that stays in the library and can never be checked out."""

    # Sets the inherited Book fields, the edition, and marks it non-lendable.
    def __init__(self, title, author, isbn, year, genre, edition):
        super().__init__(title, author, isbn, year, genre)
        self.available = False
        self.edition = edition

    # Adds the reference/edition line under the Book line.
    def __str__(self):
        return (super().__str__()
                + f"\n  [Reference — Edition {self.edition} — In-Library Use Only]")

    # Override: reference books can't be borrowed, so always refuse.
    def check_out(self, patron_name):
        print("Reference books are for in-library use only "
              "and cannot be checked out.")
        return False

    # Override: nothing to return, so nothing changes.
    def return_book(self):
        return "Reference books do not need to be returned."

    # Override: always shows in-library use with the edition number.
    def get_status(self):
        return f"In-Library Use Only (Edition {self.edition})"


# -----------------------------------------------------------------------------
# ADVANCED LEVEL: Library class (not a subclass of Book)
# -----------------------------------------------------------------------------
class Library:
    """Manages a whole collection of Book objects and its CSV file."""

    CSV_HEADER = ["type", "title", "author", "isbn", "year", "genre",
                  "available", "borrower", "extra1", "extra2"]

    # Stores the library's name and starts with an empty collection.
    def __init__(self, name):
        self.name = name
        self.collection = []

    # Adds a Book (or subclass) object to the collection.
    def add_book(self, book):
        self.collection.append(book)

    # Removes the book with this ISBN; returns True if removed, else False.
    def remove_book(self, isbn):
        book = self.find_by_isbn(isbn)
        if book is None:
            return False
        self.collection.remove(book)
        return True

    # Returns the first book with an exact ISBN match, or None.
    def find_by_isbn(self, isbn):
        for book in self.collection:
            if book.isbn == isbn:
                return book
        return None

    # Returns books whose author contains the search text (case-insensitive).
    def find_by_author(self, author):
        return [book for book in self.collection
                if author.lower() in book.author.lower()]

    # Returns books whose genre matches the search text (case-insensitive).
    def find_by_genre(self, genre):
        return [book for book in self.collection
                if book.genre.lower() == genre.lower()]

    # Returns every book that is currently available.
    def get_available_books(self):
        return [book for book in self.collection if book.available]

    # Returns books lent to a patron (reference books are never lent out).
    def get_checked_out_books(self):
        return [book for book in self.collection
                if not book.available and not isinstance(book, ReferenceBook)]

    # Builds and returns a multi-line report string about the collection.
    def generate_report(self):
        line = "=" * 44
        checked_out = self.get_checked_out_books()

        # Count each type; subclasses are checked before the base Book class.
        counts = {"Print Books": 0, "eBooks": 0, "Audiobooks": 0,
                  "Reference": 0}
        for book in self.collection:
            if isinstance(book, EBook):
                counts["eBooks"] += 1
            elif isinstance(book, AudioBook):
                counts["Audiobooks"] += 1
            elif isinstance(book, ReferenceBook):
                counts["Reference"] += 1
            else:
                counts["Print Books"] += 1

        report = [line,
                  f"   LIBRARY REPORT: {self.name}",
                  line,
                  f"{'Total books in collection':<26}: {len(self.collection)}",
                  f"{'Available':<26}: {len(self.get_available_books())}",
                  f"{'Checked out':<26}: {len(checked_out)}",
                  "",
                  "--- Collection by Type ---"]
        for label, count in counts.items():
            report.append(f"{label:<14}: {count}")
        report.append("")
        report.append("--- Currently Checked Out ---")
        if checked_out:
            for book in checked_out:
                report.append(f"  {repr(book.title):<30} ->  {book.borrower}")
        else:
            report.append("  (none)")
        report.append(line)
        return "\n".join(report)

    # Writes the whole collection to a CSV file; returns how many rows saved.
    def save_to_csv(self, filename):
        try:
            with open(filename, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(self.CSV_HEADER)
                for book in self.collection:
                    # Check subclasses first, since every subclass is a Book.
                    if isinstance(book, EBook):
                        book_type = "EBook"
                        extra1, extra2 = book.file_format, book.file_size_mb
                    elif isinstance(book, AudioBook):
                        book_type = "AudioBook"
                        extra1, extra2 = book.narrator, book.duration_hours
                    elif isinstance(book, ReferenceBook):
                        book_type = "ReferenceBook"
                        extra1, extra2 = book.edition, ""
                    else:
                        book_type = "Book"
                        extra1, extra2 = "", ""
                    borrower = book.borrower if book.borrower else ""
                    writer.writerow([book_type, book.title, book.author,
                                     book.isbn, book.year, book.genre,
                                     book.available, borrower, extra1, extra2])
            return len(self.collection)
        except Exception as error:
            print(f"Sorry, the library could not be saved to '{filename}': "
                  f"{error}")
            return 0

    # Rebuilds the collection from a CSV file; returns how many rows loaded.
    def load_from_csv(self, filename):
        loaded = 0
        try:
            with open(filename, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                self.collection.clear()  # avoid duplicates on repeated loads
                for row in reader:
                    title, author = row["title"], row["author"]
                    isbn, genre = row["isbn"], row["genre"]
                    year = int(row["year"])
                    book_type = row["type"]

                    if book_type == "Book":
                        book = Book(title, author, isbn, year, genre)
                    elif book_type == "EBook":
                        book = EBook(title, author, isbn, year, genre,
                                     row["extra1"], float(row["extra2"]))
                    elif book_type == "AudioBook":
                        book = AudioBook(title, author, isbn, year, genre,
                                         row["extra1"], float(row["extra2"]))
                    elif book_type == "ReferenceBook":
                        book = ReferenceBook(title, author, isbn, year, genre,
                                             int(row["extra1"]))
                    else:
                        raise ValueError(f"unknown book type '{book_type}'")

                    # Restore saved state from the CSV text values.
                    book.available = (row["available"] == "True")
                    book.borrower = row["borrower"] if row["borrower"] else None
                    self.collection.append(book)
                    loaded += 1
            return loaded
        except FileNotFoundError:
            print(f"Note: '{filename}' was not found, so no saved catalog was "
                  f"loaded. A new file will be created when you save.")
            return 0
        except ValueError as error:
            print(f"Could not finish loading '{filename}' — bad data in a row "
                  f"({error}). {loaded} book(s) were loaded.")
            return loaded
        except Exception as error:
            print(f"Unexpected problem loading '{filename}': {error}")
            return loaded


# -----------------------------------------------------------------------------
# MAIN PROGRAM helpers
# -----------------------------------------------------------------------------

# Prints a section heading.
def print_heading(text):
    print(f"\n=== {text} ===")


# Prints every book in a list, or a message if the list is empty.
def print_books(books):
    if not books:
        print("  (no matching books)")
    for book in books:
        print(book)


# Returns the hardcoded starter books used by the demos and the first run.
def make_starter_books():
    return [
        Book("The Great Gatsby", "F. Scott Fitzgerald", "978-0743273565",
             1925, "Classic Fiction"),
        Book("Educated", "Tara Westover", "978-0399590504", 2018, "Memoir"),
        Book("Dune", "Frank Herbert", "978-0441013593", 1965,
             "Science Fiction"),
        Book("To Kill a Mockingbird", "Harper Lee", "978-0061120084", 1960,
             "Classic Fiction"),
        Book("Sapiens", "Yuval Noah Harari", "978-0062316097", 2015,
             "History"),
        Book("Atomic Habits", "James Clear", "978-0735211292", 2018,
             "Self-Help"),
    ]


# BASE LEVEL demo: the six required steps on a plain list of Book objects.
def run_base_demo():
    collection = make_starter_books()

    # Step 1: display the full collection using __str__.
    print_heading("Full Collection")
    for book in collection:
        print(book)

    # Step 2: check out the first two books to different patrons.
    print()
    for book, patron in [(collection[0], "Jordan"), (collection[1], "Priya")]:
        if book.check_out(patron):
            print(f"'{book.title}' checked out to {patron}.")
        else:
            print(f"'{book.title}' is already checked out.")

    # Step 3: try to check out the first book again (should return False).
    if collection[0].check_out("Marcus"):
        print(f"'{collection[0].title}' checked out to Marcus.")
    else:
        print(f"'{collection[0].title}' is already checked out.")

    # Step 4: return the second checked-out book.
    print()
    print(collection[1].return_book())

    # Step 5: sorted view by title (sorted() leaves the original list as is).
    print_heading("Sorted by Title")
    for book in sorted(collection, key=lambda b: b.title):
        print(book)

    # Step 6: only available books, filtered with a list comprehension.
    print_heading("Available Books")
    available_books = [book for book in collection if book.available]
    for book in available_books:
        print(book)


# INTERMEDIATE LEVEL demo: same method calls on a mixed list of all four types.
def run_polymorphism_demo():
    mixed_collection = [
        Book("The Great Gatsby", "F. Scott Fitzgerald", "978-0743273565",
             1925, "Classic Fiction"),
        Book("Dune", "Frank Herbert", "978-0441013593", 1965,
             "Science Fiction"),
        EBook("Clean Code", "Robert C. Martin", "978-0132350884", 2008,
              "Programming", "EPUB", 1.2),
        EBook("Python Crash Course", "Eric Matthes", "978-1718502703", 2023,
              "Programming", "PDF", 8.4),
        AudioBook("Becoming", "Michelle Obama", "978-0525633754", 2018,
                  "Memoir", "Michelle Obama", 19.0),
        AudioBook("The Alchemist", "Paulo Coelho", "978-0062315007", 1988,
                  "Fiction", "Jeremy Irons", 4.0),
        ReferenceBook("The Chicago Manual of Style", "Univ. of Chicago Press",
                      "978-0226287058", 2017, "Reference", 17),
        ReferenceBook("Oxford English Dictionary", "Oxford Univ. Press",
                      "978-0198611868", 1989, "Reference", 2),
    ]

    print_heading("Polymorphism Demonstration")
    for item in mixed_collection:
        print()
        print(item)
        result = item.check_out("Test Patron")
        print(f"  check_out result: {result}")
        print(f"  status: {item.get_status()}")

    # Subclass-only methods.
    print_heading("Subclass-Specific Methods")
    print(mixed_collection[2].get_download_info())
    print(mixed_collection[4].get_listening_info())
    print(mixed_collection[5].get_listening_info())


# Asks for text until the user types something that isn't blank.
def ask_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  Please enter a value.")


# Asks for a number until the user enters one of the right type.
def ask_number(prompt, number_type):
    while True:
        try:
            return number_type(input(prompt).strip())
        except ValueError:
            print("  Please enter a valid number.")


# Menu option [2]: asks for the book type and its fields, then adds it.
def add_book_from_input(library):
    print("Book types: [1] Book  [2] EBook  [3] AudioBook  [4] ReferenceBook")
    choice = input("Choose a type: ").strip().lower()

    isbn = ask_text("ISBN: ")
    if library.find_by_isbn(isbn) is not None:
        print(f"A book with ISBN {isbn} is already in the library.")
        return
    title = ask_text("Title: ")
    author = ask_text("Author: ")
    year = ask_number("Year: ", int)
    genre = ask_text("Genre: ")

    if choice in ("1", "book"):
        book = Book(title, author, isbn, year, genre)
    elif choice in ("2", "ebook"):
        file_format = ask_text("File format (e.g. PDF, EPUB): ")
        file_size_mb = ask_number("File size in MB: ", float)
        book = EBook(title, author, isbn, year, genre, file_format,
                     file_size_mb)
    elif choice in ("3", "audiobook"):
        narrator = ask_text("Narrator: ")
        duration_hours = ask_number("Duration in hours: ", float)
        book = AudioBook(title, author, isbn, year, genre, narrator,
                         duration_hours)
    elif choice in ("4", "referencebook", "reference"):
        edition = ask_number("Edition number: ", int)
        book = ReferenceBook(title, author, isbn, year, genre, edition)
    else:
        print("That isn't one of the book types. Nothing was added.")
        return

    library.add_book(book)
    print(f"Added '{book.title}' to {library.name}.")


# ADVANCED LEVEL: interactive menu loop that runs until the user quits.
def run_interactive_menu(library):
    menu = ("\n[1] Display all books        [2] Add a book\n"
            "[3] Check out a book         [4] Return a book\n"
            "[5] Search by author         [6] Search by genre\n"
            "[7] Display available books  [8] Generate report\n"
            "[9] Remove a book            [q] Save and quit")

    while True:
        print(menu)
        choice = input("Choose an option: ").strip().lower()

        if choice == "1":
            print_heading(f"All Books in {library.name}")
            print_books(library.collection)

        elif choice == "2":
            add_book_from_input(library)

        elif choice == "3":
            book = library.find_by_isbn(ask_text("ISBN of the book: "))
            if book is None:
                print("No book with that ISBN was found.")
            elif book.check_out(ask_text("Patron name: ")):
                print(f"Success: '{book.title}' — {book.get_status()}.")
            else:
                print(f"'{book.title}' could not be checked out "
                      f"({book.get_status()}).")

        elif choice == "4":
            book = library.find_by_isbn(ask_text("ISBN of the book: "))
            if book is None:
                print("No book with that ISBN was found.")
            elif book.get_status() == "Available":
                print(f"'{book.title}' is not checked out.")
            else:
                print(book.return_book())

        elif choice == "5":
            print_books(library.find_by_author(ask_text("Author to search: ")))

        elif choice == "6":
            print_books(library.find_by_genre(ask_text("Genre to search: ")))

        elif choice == "7":
            print_heading("Available Books")
            print_books(library.get_available_books())

        elif choice == "8":
            print(library.generate_report())

        elif choice == "9":
            isbn = ask_text("ISBN of the book to remove: ")
            if library.remove_book(isbn):
                print(f"Book {isbn} was removed.")
            else:
                print(f"No book with ISBN {isbn} was found. Nothing removed.")

        elif choice in ("q", "quit"):
            saved = library.save_to_csv("library.csv")
            print(f"Saved {saved} book(s) to library.csv. Goodbye!")
            break

        else:
            print("Please choose one of the menu options.")


# Runs the Base demo, the Intermediate demo, then the Advanced menu.
def main():
    print("#" * 60)
    print("BASE LEVEL")
    print("#" * 60)
    run_base_demo()

    print("\n" + "#" * 60)
    print("INTERMEDIATE LEVEL")
    print("#" * 60)
    run_polymorphism_demo()

    print("\n" + "#" * 60)
    print("ADVANCED LEVEL")
    print("#" * 60)
    library = Library("Riverside Public")
    loaded = library.load_from_csv("library.csv")
    if loaded == 0 and not library.collection:
        # First run: start the catalog with the starter books plus one of
        # each special type, so every kind of book can be tried in the menu.
        for book in make_starter_books():
            library.add_book(book)
        library.add_book(EBook("Clean Code", "Robert C. Martin",
                               "978-0132350884", 2008, "Programming",
                               "EPUB", 1.2))
        library.add_book(AudioBook("Becoming", "Michelle Obama",
                                   "978-0525633754", 2018, "Memoir",
                                   "Michelle Obama", 19.0))
        library.add_book(ReferenceBook("The Chicago Manual of Style",
                                       "Univ. of Chicago Press",
                                       "978-0226287058", 2017, "Reference",
                                       17))
        print(f"Started {library.name} with {len(library.collection)} "
              f"starter books.")
    else:
        print(f"Loaded {loaded} book(s) from library.csv.")
    run_interactive_menu(library)


if __name__ == "__main__":
    main()
