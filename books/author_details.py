
import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from books.models import Author

try:
    author = Author.objects.get(pk=1)

    print("Author Details:")
    print("ID:", author.id)
    print("Name:", author.name)
    print("Birth Date:", author.birth_date)
    print("Country:", author.country)

    print("\nBooks by this Author:")

    for book in author.books.all():
        print("Title:", book.title)
        print("Published Date:", book.published_date)
        print("ISBN:", book.isbn)

except Author.DoesNotExist:
    print("Author not found!")
