
import os
import sys
import django

# Project ka main folder Python path mein add karo
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from books.models import Book

books = Book.objects.all()

print("All Books:")

for book in books:
    print("Title:", book.title)
    print("Author:", book.author)
    print("Published Date:", book.published_date)
    print("ISBN:", book.isbn)
    print("----------------------")
