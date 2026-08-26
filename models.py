# pyrefly: ignore [missing-import]
from django.db import models
# pyrefly: ignore [missing-import]
from django.utils import timezone


class Book(models.Model):
    class StatusChoices(models.TextChoices):
        AVAILABLE = 'AVAILABLE', 'Available'
        CHECKED_OUT = 'CHECKED_OUT', 'Checked Out'
        MAINTENANCE = 'MAINTENANCE', 'In Maintenance'
        LOST = 'LOST', 'Lost'

    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    isbn = models.CharField('ISBN', max_length=20, unique=True, db_index=True)
    status = models.CharField(
        max_length=20,
        choices=StatusChoices.choices,
        default=StatusChoices.AVAILABLE,
        db_index=True
    )

    class Meta:
        app_label = 'library'
        ordering = ['title']
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['title']),
        ]

    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn})"


class Borrower(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    membership_date = models.DateField(default=timezone.now)

    class Meta:
        app_label = 'library'
        ordering = ['name']
        indexes = [
            models.Index(fields=['email']),
        ]

    def __str__(self):
        return f"{self.name} ({self.email})"


class CheckoutRecord(models.Model):
    book = models.ForeignKey(
        Book,
        on_delete=models.PROTECT,
        related_name='checkout_records'
    )
    borrower = models.ForeignKey(
        Borrower,
        on_delete=models.PROTECT,
        related_name='checkout_records'
    )
    checkout_date = models.DateField(default=timezone.now)
    due_date = models.DateField()
    returned = models.BooleanField(default=False, verbose_name="Returned")

    class Meta:
        app_label = 'library'
        ordering = ['-checkout_date']
        indexes = [
            models.Index(fields=['returned', 'due_date']),
            models.Index(fields=['checkout_date']),
        ]

    def __str__(self):
        status = "Returned" if self.returned else "Active"
        return f"'{self.book.title}' - {self.borrower.name} [{status}]"
