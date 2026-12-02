
from datetime import date

import django.db.models.deletion
from django.db import migrations, models


def copy_authors(apps, schema_editor):
    Author = apps.get_model('books', 'Author')
    Book = apps.get_model('books', 'Book')

    for book in Book.objects.all():
        author_name = book.author

        author, created = Author.objects.get_or_create(
            name=author_name,
            defaults={
                'birth_date': date(2000, 1, 1),
                'country': 'Unknown',
            }
        )

        book.author_new = author
        book.save(update_fields=['author_new'])


class Migration(migrations.Migration):

    dependencies = [
        ('books', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Author',
            fields=[
                ('id', models.BigAutoField(
                    auto_created=True,
                    primary_key=True,
                    serialize=False,
                    verbose_name='ID'
                )),
                ('name', models.CharField(max_length=100)),
                ('birth_date', models.DateField()),
                ('country', models.CharField(max_length=100)),
            ],
        ),

        migrations.AddField(
            model_name='book',
            name='author_new',
            field=models.ForeignKey(
                null=True,
                blank=True,
                on_delete=django.db.models.deletion.CASCADE,
                related_name='books',
                to='books.author'
            ),
        ),

        migrations.RunPython(copy_authors, migrations.RunPython.noop),

        migrations.RemoveField(
            model_name='book',
            name='author',
        ),

        migrations.RenameField(
            model_name='book',
            old_name='author_new',
            new_name='author',
        ),
    ]
