from django.db import models

class BooksModel(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    published_year = models.PositiveIntegerField()
    is_before_christ = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.title} by {self.author} ({self.published_year})"