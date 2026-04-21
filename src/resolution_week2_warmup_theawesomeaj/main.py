import requests
import sys
import argparse
import os
import json

BOOKS_FILE = "books.json"

def load_books():
    if not os.path.exists(BOOKS_FILE):
        return []
    with open(BOOKS_FILE, "r") as file:
        return json.load(file)

def save_book(books):
    with open(BOOKS_FILE, "w") as file:
        json.dump(books, file, indent=2)

def main():

    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")

    add_parser = subparsers.add_parser("add", help="Add a book to your reading list")
    add_parser.add_argument("isbn", type=str, help="ISBN of book to add to your reading list")
    add_parser.add_argument("priority", type=str, help="What is your priority to read this book?")

    book_parser = subparsers.add_parser("lookup", help="Lookup a book by ISBN")
    book_parser.add_argument("isbn", type=str, help="ISBN of the book")

    format_group = book_parser.add_mutually_exclusive_group()
    format_group.add_argument("--json", action="store_true", help="Output raw JSON")
    format_group.add_argument("--text", action="store_true", help="Output formatted text")

    author_parser = subparsers.add_parser("author", help="Lookup a Author of a book by ISBN")
    author_parser.add_argument("isbn", type=str, help="ISBN of the book")

    
    pages_parser = subparsers.add_parser("pages", help="Lookup amount of pages of a book by ISBN")
    pages_parser.add_argument("isbn", type=str, help="ISBN of the book")

    args = parser.parse_args()

    if args.command == "lookup":
        url = f"https://openlibrary.org/isbn/{args.isbn}.json"
        req = requests.get(url)

        if req.status_code != 200:
            print(f"Book not found with ISBN {args.isbn}")
            sys.exit(1)

        book = req.json()

        if args.json:
            print(json.dumps(book, indent=2))
        else:
            print(f"Title: {book["title"]}")
            print(f'Publish Date: {book.get("publish_date", "Unknown")}')

    elif args.command == "author":
        url = f"https://openlibrary.org/isbn/{args.isbn}.json"
        req = requests.get(url)

        if req.status_code != 200:
            print(f"Book not found with ISBN {args.isbn}")
            sys.exit(1)

        book = req.json()

        if "authors" in book:
            author_key = book["authors"][0]["key"]
            author_req = requests.get(f"https://openlibrary.org{author_key}.json")

            if author_req.status_code == 200:
                author = author_req.json()
                print(f'Author: {author["name"]}')

    if args.command == "pages":
        url = f"https://openlibrary.org/isbn/{args.isbn}.json"
        req = requests.get(url)

        if req.status_code != 200:
            print(f"Book not found with ISBN {args.isbn}")
            sys.exit(1)

        book = req.json()

        print(f"There are {book["number_of_pages"]} pages in {book["title"]}")
 
    elif args.command is None:
        parser.print_help()

    

    elif args.command == "add":
        books = load_books()
        if len(books) == 0:
            new_id = 1
        else:
            new_id = books[-1]["id"] + 1
        books.append({
            "id": new_id, 
            "isbn": args.isbn, 
            "priority": args.priority
            })
        save_book(books)

        print(f"Book {args.list} added to your reading list with ID of {new_id}")

if __name__ == "__main__":
    main()