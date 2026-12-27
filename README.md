# Campus Library Manager

Run this project with:

```bash
python3 main.py
```

## Deliverables

### Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?

`LibraryItem` is abstract because it represents a general library item rather than one specific item type. It uses `@abstractmethod` to require each child class to implement `late_fee()`. If `DVD` forgets to implement `late_fee()`, `DVD` remains abstract, and Python raises `TypeError` when code tries to create a `DVD` object.

### What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?

Reading `item.__available` from outside the class raises `AttributeError` because double underscores make the attribute private within normal class usage. Python name-mangles it to prevent accidental external access. We use `is_available()` because it is the public method designed to safely read the private availability value without exposing a way to change it directly.

### What is the difference between `LibraryItem.total_items` and `self.title`?

`LibraryItem.total_items` is a class attribute shared by all library-item objects and counts every item created by a constructor. `self.title` is an instance attribute because it belongs to one particular item and can have a different value for each object.
