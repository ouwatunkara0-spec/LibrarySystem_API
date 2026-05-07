# Library Management System using Asynchronous Programming
# Demonstrates multiple users borrowing and returning books at the same time

import asyncio

# ---------------- DATA STORAGE ----------------
books = [
    {"id": 1, "title": "Python Programming", "author": "John Smith", "available": True},
    {"id": 2, "title": "Data Structures", "author": "Jane Doe", "available": True},
    {"id": 3, "title": "Web Development", "author": "Alice Brown", "available": True},
]

# ---------------- DISPLAY BOOKS ----------------
def display_books():
    print("\n--- Current Library Status ---")
    for book in books:
        status = "Available" if book["available"] else "Borrowed"
        print(f'{book["id"]} - {book["title"]} by {book["author"]} ({status})')


# ---------------- ASYNC BORROW FUNCTION ----------------
async def borrow_book(user_name, book_id):
    print(f"{user_name} is requesting to borrow Book ID {book_id}...")
    
    # Simulate processing delay
    await asyncio.sleep(2)

    for book in books:
        if book["id"] == book_id:
            if book["available"]:
                book["available"] = False
                print(f"✅ {user_name} successfully borrowed '{book['title']}'")
            else:
                print(f"❌ {user_name} could not borrow '{book['title']}' (Already Borrowed)")
            return

    print(f"⚠️ Book ID {book_id} not found.")


# ---------------- ASYNC RETURN FUNCTION ----------------
async def return_book(user_name, book_id):
    print(f"{user_name} is returning Book ID {book_id}...")
    
    # Simulate processing delay
    await asyncio.sleep(1)

    for book in books:
        if book["id"] == book_id:
            book["available"] = True
            print(f"🔄 {user_name} successfully returned '{book['title']}'")
            return

    print(f"⚠️ Book ID {book_id} not found.")


# ---------------- MAIN ASYNC PROGRAM ----------------
async def main():
    display_books()

    print("\n--- Multiple Users Performing Actions Simultaneously ---")

    # Multiple students borrow/return at the same time
    await asyncio.gather(
        borrow_book("SOREA", 1),
        borrow_book("MAMATU", 2),
        borrow_book("BINTU", 1),   # Same book request to test conflict
        return_book("UMARU", 3)
    )

    display_books()


# Run async program
asyncio.run(main())