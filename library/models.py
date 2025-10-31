from django.db import models

# Create your models here.

class LibraryBook(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=20, unique=True)
    available = models.BooleanField(default=True)

    class Meta:
        ordering = ['author']
        indexes = [
            models.Index(fields=['isbn'], name='isbn_idx'),  # видаліть unique=True
        ]

    def __str__(self):
        return f"{self.title} by {self.author}"
