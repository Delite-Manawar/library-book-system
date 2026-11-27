# library-book-system
Library Book Management System

#Week 6 Programming Assignment for Programming Fundamentals (Python), on object-oriented programming.

Tier attempted: Advanced (includes all Base and Intermediate requirements)

##What it does
Base: A Book class with __init__, __str__, check_out, return_book and get_status, demonstrated on a list of six books (check-outs, a return, a sorted view and an available-only filter).
Intermediate: EBook, AudioBook and ReferenceBook subclasses that inherit from Book, call super().__init__() and override methods. A polymorphism demo calls the same methods on a mixed list of all four types.
Advanced: A Library class that adds, removes and searches books, builds a report, and saves and loads the catalog with library.csv. An interactive menu runs until the user quits.
##How to run
python library_book_system.py

The program runs the Base and Intermediate demos, then opens the menu. Choosing q saves the catalog to library.csv. The next run loads it back.
