from django.contrib import admin
from books.models import Books, Authors, Genre, BookFiles

@admin.register(Books)
class BooksAdmin(admin.ModelAdmin):
    pass

@admin.register(Authors)
class AuthorsAdmin(admin.ModelAdmin):
    pass

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    pass

@admin.register(BookFiles)
class BoofFilesAdmin(admin.ModelAdmin):
    pass
