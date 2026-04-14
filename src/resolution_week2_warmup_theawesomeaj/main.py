import requests
import sys
import argparse

def main():

    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")

    book_parser = subparsers.add_parser("lookup", help="Lookup a book by ISBN")
    book_parser.add_argument("isbn", type=str, help="ISBN of the book")

    args = parser.parse_args()

    if args.command == "lookup":
        url = f"https://openlibrary.org/isbn/{args.isbn}.json"
        req = requests.get(url)

        if req.status_code != 200:
            print(f"Book not found with ISBN {args.isbn}")
            sys.exit(1)

        book = req.json()

        print(f"Title: {book["title"]}")
        print(f'Publish Date: {book.get("publish_date", "Unknown")}')

    if args.command is None:
        parser.print_help()

if __name__ == "__main__":
    main()