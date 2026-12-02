
import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from books.models import Author
from django.db.models import Count

authors = Author.objects.annotate(
    total_books=Count('books')
)

print("Authors and Their Book Counts:")

for author in authors:
    print("Author:", author.name)
    print("Total Books:", author.total_books)
    print("----------------------")
