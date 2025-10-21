from django.db import models

class Authors(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    second_name = models.CharField(max_length=50)
    def __str__(self):
        return f"{self.first_name} {self.last_name} {self.second_name}"
    class Meta:
        verbose_name = "Авторы"
        verbose_name_plural = "Авторы"

class Genre(models.Model):
    genre = models.CharField(max_length=100)
    def __str__(self):
        return f"{self.genre}"
    class Meta:
        verbose_name = "Жанр"
        verbose_name_plural = "Жанры"

class BookFiles(models.Model):
    name = models.CharField(blank=True, null=True, max_length=200000)
    file = models.FileField()
    def __str__(self):
        return f"{self.name}"
    class Meta:
        verbose_name = "Файл книги"
        verbose_name_plural = "Файлы книг"

class Books(models.Model):
    name = models.CharField(max_length=300)
    image = models.ImageField(upload_to='images/')
    author = models.ForeignKey(Authors, on_delete=models.CASCADE)
    description = models.TextField()
    realese_year = models.BigIntegerField()
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    age_limit = models.IntegerField()
    rating = models.IntegerField()
    ISBM = models.CharField(max_length=15, null=True, blank=True)
    file = models.ForeignKey(BookFiles, on_delete=models.CASCADE)
    pages = models.CharField(max_length=100000)
    def __str__(self):
        return self.name
    class Meta:
        verbose_name = "Книга"
        verbose_name_plural = "Книги"

# null=True, blank=True