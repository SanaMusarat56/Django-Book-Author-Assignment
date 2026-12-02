
import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from books.models import Book

try:
    book = Book.objects.get(pk=1)

    print("Book Found!")
    print("ID:", book.id)
    print("Title:", book.title)
    print("Author:", book.author)
    print("Published Date:", book.published_date)
    print("ISBN:", book.isbn)

except Book.DoesNotExist:
    print("Book not found!")
