from decimal import Decimal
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
    penalty_fee = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=Decimal('0.00'),
        verbose_name="Penalty Fee",
        help_text="Base or daily penalty fee rate"
    )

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

    @property
    def days_until_due(self):
        """Return number of days remaining until due date (negative if overdue)."""
        if not self.due_date:
            return 0
        return (self.due_date - timezone.localdate()).days

    @property
    def calculated_penalty_fee(self):
        """Calculate the total accumulated daily penalty fee if active and overdue."""
        if self.returned:
            return Decimal('0.00')
        today = timezone.localdate()
        if self.due_date and today > self.due_date:
            days_overdue = (today - self.due_date).days
            rate = self.penalty_fee if self.penalty_fee > 0 else Decimal('1.00')
            return Decimal(days_overdue) * rate
        return Decimal('0.00')

    @property
    def is_due_soon(self):
        """Flag if active checkout is within 2 days of due date (0 <= days_until_due <= 2)."""
        return not self.returned and 0 <= self.days_until_due <= 2

    @property
    def is_overdue(self):
        """Flag if active checkout is past its due date."""
        return not self.returned and self.days_until_due < 0
