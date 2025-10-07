from django.contrib import admin

from .models import Author, Publishment, Book, Genre

admin.site.register(Genre)
admin.site.register(Author)
admin.site.register(Publishment)
admin.site.register(Book)