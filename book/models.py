from django.db import models

class Book(models.Model):

    book_title = models.CharField(
        null=False,
        blank=False,
        max_length=100
    )

    author = models.CharField(
        null=False,
        blank=False,
        max_length=100
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )
    updata_date = models.DateTimeField(
        auto_now=True
    )
