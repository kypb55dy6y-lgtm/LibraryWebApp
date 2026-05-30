from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)

BOOK_FILE = "books.json"

def load_books():
    if os.path.exists(BOOK_FILE):
        with open(BOOK_FILE, "r") as file:
            return json.load(file)
    return []

def save_books(books):
    with open(BOOK_FILE, "w") as file:
        json.dump(books, file, indent=4)

@app.route("/")
def home():
    books = load_books()
    return render_template("index.html", books=books)

@app.route("/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        books = load_books()

        new_book = {
            "id": request.form["id"],
            "title": request.form["title"],
            "author": request.form["author"],
            "issued": False
        }

        books.append(new_book)
        save_books(books)

        return redirect("/")

    return render_template("add_book.html")

if __name__ == "__main__":
    app.run(debug=True)