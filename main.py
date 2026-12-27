# main.py
from models import Book, DVD, LibraryItem, Magazine, Member

book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Tech Today", 2, 42)
dvd = DVD("Space Odyssey", 3, 149)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

print("=== 1. Borrowing & Already-Borrowed Error ===")
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    print("Alice's borrowed titles:", alice.borrowed_titles())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)

print("\n=== 2. Borrow-Limit Error, Not-Borrowed Error & Returning Items ===")
try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
    bob.borrow(dvd)  # should fail: Bob's max_items is 1
except ValueError as e:
    print("Could not borrow:", e)

try:
    alice.return_item(dvd)  # should fail: Alice never borrowed dvd
except ValueError as e:
    print("Could not return:", e)

try:
    fee = alice.return_item(book, days_late=2)
    print(f"Alice returned '{book.title}' (2 days late) -> fee: Rs {fee}")
    print("Alice's borrowed titles after return:", alice.borrowed_titles())

    on_time_fee = bob.return_item(magazine)
    print(f"Bob returned '{magazine.title}' (on time) -> fee: Rs {on_time_fee}")
except ValueError as e:
    print("Unexpected return error:", e)

print("\n=== 3. Polymorphism: Late Fees (No Type Checks) ===")
items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

print("\n=== 4. Shared Class Attribute ===")
print("Total items created (via Book.total_items):", Book.total_items)
print("Total items created (via LibraryItem.total_items):", LibraryItem.total_items)

print("\n=== 5. Encapsulation Check ===")
try:
    print(book.__available)
except AttributeError as e:
    print("Direct access to book.__available blocked -> AttributeError:", e)
print("Proper check via book.is_available():", book.is_available())
