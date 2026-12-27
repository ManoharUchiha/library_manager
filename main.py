from models import Book, DVD, LibraryItem, Magazine, Member


book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Science Weekly", 2, 42)
dvd = DVD("Planet Earth", 3, 120)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

try:
    LibraryItem("Abstract item", 0)
except TypeError:
    print("LibraryItem is abstract and cannot be created directly.")

try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
except ValueError as error:
    print("Could not borrow:", error)

try:
    bob.borrow(book)
except ValueError as error:
    print("Could not borrow:", error)

try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
except ValueError as error:
    print("Could not borrow:", error)

try:
    bob.borrow(dvd)
except ValueError as error:
    print("Could not borrow:", error)

try:
    bob.return_item(dvd)
except ValueError as error:
    print("Could not return:", error)

late_fee = alice.return_item(book, days_late=3)
print("Alice returned:", book.title)
print("Late fee:", f"Rs {late_fee}")

print("Alice's borrowed titles:", alice.borrowed_titles())
print("Bob's borrowed titles:", bob.borrowed_titles())
print("Book availability:", book.is_available())

try:
    print(book.__available)
except AttributeError:
    print("Direct access to private availability raised AttributeError.")

items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

print("Total items created:", LibraryItem.total_items)
