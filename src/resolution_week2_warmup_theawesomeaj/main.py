import requests
import sys
import argparse

def main():

    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")

    book_parser = subparsers.add_parser("lookup", help="Lookup a book by ISBN")
    book_parser.add_argument("isbn", type=str, help="ISBN of the book")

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

if __name__ == "__main__":
    main()