
from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

books = []
next_id = 1

# Common HTML page
PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Library Book Tracker</title>
    <style>
        body {
            font-family: Arial;
            background: #f2f4f7;
            margin: 40px;
        }
        .container {
            background: white;
            padding: 25px;
            border-radius: 10px;
            max-width: 900px;
            margin: auto;
        }
        input, button {
            padding: 10px;
            margin: 5px;
        }
        button {
            background: #2563eb;
            color: white;
            border: none;
            cursor: pointer;
            border-radius: 5px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }
        th {
            background: #2563eb;
            color: white;
        }
        a {
            margin-right: 10px;
        }
        .available { color: green; }
        .issued { color: red; }
    </style>
</head>
<body>
<div class="container">

<h1>Library Book Tracker - Version 2</h1>
<p>Welcome to our Digital Library Management System!</p>

<h2>Add Book</h2>

<form action="/add" method="POST">
    <input name="title" placeholder="Book Title" required>
    <input name="author" placeholder="Author Name" required>
    <button type="submit">Add Book</button>
</form>

<h2>Search Book</h2>

<form action="/search" method="GET">
    <input name="title" placeholder="Search by title" required>
    <button type="submit">Search</button>
    <a href="/">Show All</a>
</form>

<h2>Book Details</h2>

<table>
<tr>
    <th>ID</th>
    <th>Title</th>
    <th>Author</th>
    <th>Status</th>
    <th>Action</th>
</tr>

{% for book in books %}
<tr>
    <td>{{ book.id }}</td>
    <td>{{ book.title }}</td>
    <td>{{ book.author }}</td>
    <td>
        {% if book.status == 'Available' %}
        <span class="available">Available</span>
        {% else %}
        <span class="issued">Issued</span>
        {% endif %}
    </td>
    <td>
        {% if book.status == 'Available' %}
        <a href="/issue/{{ book.id }}">Issue</a>
        {% else %}
        <a href="/return/{{ book.id }}">Return</a>
        {% endif %}
    </td>
</tr>
{% endfor %}

</table>

<h3>Total Books: {{ books|length }}</h3>

<a href="/available">View Available Books</a>

</div>
</body>
</html>
"""


# Home page - Display all books
@app.route("/")
def home():
    return render_template_string(PAGE, books=books)


# Add a new book
@app.route("/add", methods=["POST"])
def add_book():

    global next_id

    title = request.form.get("title", "").strip()
    author = request.form.get("author", "").strip()

    if title and author:

        book = {
            "id": next_id,
            "title": title,
            "author": author,
            "status": "Available"
        }

        books.append(book)
        next_id += 1

    return redirect(url_for("home"))


# Issue book
@app.route("/issue/<int:book_id>")
def issue_book(book_id):

    for book in books:
        if book["id"] == book_id:
            if book["status"] == "Available":
                book["status"] = "Issued"
            break

    return redirect(url_for("home"))


# Return book
@app.route("/return/<int:book_id>")
def return_book(book_id):

    for book in books:
        if book["id"] == book_id:
            if book["status"] == "Issued":
                book["status"] = "Available"
            break

    return redirect(url_for("home"))


# Search book by title
@app.route("/search")
def search_book():

    title = request.args.get("title", "").strip().lower()

    results = [
        book for book in books
        if title in book["title"].lower()
    ]

    return render_template_string(PAGE, books=results)


# Display available books
@app.route("/available")
def available_books():

    results = [
        book for book in books
        if book["status"] == "Available"
    ]

    return render_template_string(PAGE, books=results)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

books = []
next_id = 1

# Common HTML page
PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Library Book Tracker</title>
    <style>
        body {
            font-family: Arial;
            background: #f2f4f7;
            margin: 40px;
        }
        .container {
            background: white;
            padding: 25px;
            border-radius: 10px;
            max-width: 900px;
            margin: auto;
        }
        input, button {
            padding: 10px;
            margin: 5px;
        }
        button {
            background: #2563eb;
            color: white;
            border: none;
            cursor: pointer;
            border-radius: 5px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }
        th {
            background: #2563eb;
            color: white;
        }
        a {
            margin-right: 10px;
        }
        .available { color: green; }
        .issued { color: red; }
    </style>
</head>
<body>
<div class="container">

<h1>Library Book Tracker</h1>
<p>Manage library books easily.</p>

<h2>Add Book</h2>

<form action="/add" method="POST">
    <input name="title" placeholder="Book Title" required>
    <input name="author" placeholder="Author Name" required>
    <button type="submit">Add Book</button>
</form>

<h2>Search Book</h2>

<form action="/search" method="GET">
    <input name="title" placeholder="Search by title" required>
    <button type="submit">Search</button>
    <a href="/">Show All</a>
</form>

<h2>Book Details</h2>

<table>
<tr>
    <th>ID</th>
    <th>Title</th>
    <th>Author</th>
    <th>Status</th>
    <th>Action</th>
</tr>

{% for book in books %}
<tr>
    <td>{{ book.id }}</td>
    <td>{{ book.title }}</td>
    <td>{{ book.author }}</td>
    <td>
        {% if book.status == 'Available' %}
        <span class="available">Available</span>
        {% else %}
        <span class="issued">Issued</span>
        {% endif %}
    </td>
    <td>
        {% if book.status == 'Available' %}
        <a href="/issue/{{ book.id }}">Issue</a>
        {% else %}
        <a href="/return/{{ book.id }}">Return</a>
        {% endif %}
    </td>
</tr>
{% endfor %}

</table>

<h3>Total Books: {{ books|length }}</h3>

<a href="/available">View Available Books</a>

</div>
</body>
</html>
"""


# Home page - Display all books
@app.route("/")
def home():
    return render_template_string(PAGE, books=books)


# Add a new book
@app.route("/add", methods=["POST"])
def add_book():

    global next_id

    title = request.form.get("title", "").strip()
    author = request.form.get("author", "").strip()

    if title and author:

        book = {
            "id": next_id,
            "title": title,
            "author": author,
            "status": "Available"
        }

        books.append(book)
        next_id += 1

    return redirect(url_for("home"))


# Issue book
@app.route("/issue/<int:book_id>")
def issue_book(book_id):

    for book in books:
        if book["id"] == book_id:
            if book["status"] == "Available":
                book["status"] = "Issued"
            break

    return redirect(url_for("home"))


# Return book
@app.route("/return/<int:book_id>")
def return_book(book_id):

    for book in books:
        if book["id"] == book_id:
            if book["status"] == "Issued":
                book["status"] = "Available"
            break

    return redirect(url_for("home"))


# Search book by title
@app.route("/search")
def search_book():

    title = request.args.get("title", "").strip().lower()

    results = [
        book for book in books
        if title in book["title"].lower()
    ]

    return render_template_string(PAGE, books=results)


# Display available books
@app.route("/available")
def available_books():

    results = [
        book for book in books
        if book["status"] == "Available"
    ]

    return render_template_string(PAGE, books=results)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
