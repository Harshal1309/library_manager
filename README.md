# Campus Library Manager

A Python object-oriented library management demo modeling `Book`, `Magazine`, and `DVD` items alongside `Member` borrowing, returning, late-fee calculation, encapsulation, and error handling.

## Project Structure

- `models.py` — Abstract base class `LibraryItem`, concrete subclasses (`Book`, `Magazine`, `DVD`), and `Member`.
- `main.py` — Demonstration script exercising borrowing, returning, error handling, polymorphism, shared class attributes, and encapsulation.
- `output.txt` — Full console output captured from running `main.py`.

## How to Run

Requires **Python 3.12 or later** (uses only the Python standard library; no external packages needed).

```bash
# Linux / macOS
python3 main.py

# Windows
python main.py
```

---

## Reflection Questions

### 1. Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?
`LibraryItem` is abstract because a generic "library item" does not exist on its own in the library—every real item must be a concrete type like a `Book`, `Magazine`, or `DVD` with its own late-fee rule. Making `LibraryItem` inherit from `ABC` and decorating `late_fee()` with `@abstractmethod` enforces a contract that every subclass must implement its own fee calculation while still sharing common attributes and availability methods. If `DVD` forgets to implement `late_fee()`, Python treats `DVD` as abstract as well and immediately raises a `TypeError` when you try to instantiate a `DVD` object.

### 2. What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?
Reading `item.__available` from outside `LibraryItem` raises an `AttributeError` because the double leading underscore triggers Python's name mangling (renaming it internally to `_LibraryItem__available`) to keep the attribute private. We use `is_available()` instead so external code can safely inspect an item's status through a controlled public method without directly accessing or accidentally overwriting its internal state. Keeping `__available` hidden behind `is_available()`, `mark_borrowed()`, and `mark_returned()` preserves encapsulation and guarantees that availability only changes during valid borrow and return operations.

### 3. What is the difference between `LibraryItem.total_items` and `self.title`?
`LibraryItem.total_items` is a class attribute stored on the `LibraryItem` class itself and shared across every instance, allowing it to count all books, magazines, and DVDs created so far. In contrast, `self.title` is an instance attribute attached to a specific object (`self`), meaning each item stores its own title independently of every other item. Updating `LibraryItem.total_items` modifies the single shared counter visible to all objects, whereas changing `self.title` on one instance affects only that individual item.
