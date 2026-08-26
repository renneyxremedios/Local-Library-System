from decimal import Decimal
# pyrefly: ignore [missing-import]
from django.db import transaction
# pyrefly: ignore [missing-import]
from rest_framework import serializers

try:
    from .models import Book, Borrower, CheckoutRecord
except ImportError:
    from models import Book, Borrower, CheckoutRecord


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'


class BorrowerSerializer(serializers.ModelSerializer):
    active_loans_count = serializers.SerializerMethodField()
    total_active_penalties = serializers.SerializerMethodField()

    class Meta:
        model = Borrower
        fields = [
            'id',
            'name',
            'email',
            'membership_date',
            'active_loans_count',
            'total_active_penalties',
        ]

    def get_active_loans_count(self, obj):
        return obj.checkout_records.filter(returned=False).count()

    def get_total_active_penalties(self, obj):
        active_loans = obj.checkout_records.filter(returned=False)
        total = sum((loan.calculated_penalty_fee for loan in active_loans), Decimal('0.00'))
        return str(total)


class CheckoutRecordSerializer(serializers.ModelSerializer):
    book_title = serializers.CharField(source='book.title', read_only=True)
    borrower_name = serializers.CharField(source='borrower.name', read_only=True)
    calculated_penalty_fee = serializers.DecimalField(
        max_digits=8,
        decimal_places=2,
        read_only=True
    )
    days_until_due = serializers.IntegerField(read_only=True)
    is_due_soon = serializers.BooleanField(read_only=True)
    is_overdue = serializers.BooleanField(read_only=True)

    class Meta:
        model = CheckoutRecord
        fields = [
            'id',
            'book',
            'book_title',
            'borrower',
            'borrower_name',
            'checkout_date',
            'due_date',
            'returned',
            'penalty_fee',
            'calculated_penalty_fee',
            'days_until_due',
            'is_due_soon',
            'is_overdue',
        ]

    def validate(self, attrs):
        book = attrs.get('book', getattr(self.instance, 'book', None))
        checkout_date = attrs.get('checkout_date', getattr(self.instance, 'checkout_date', None))
        due_date = attrs.get('due_date', getattr(self.instance, 'due_date', None))

        if self.instance is None and book and book.status != Book.StatusChoices.AVAILABLE:
            raise serializers.ValidationError({
                'book': f"This book is currently '{book.get_status_display()}' and cannot be checked out."
            })

        if checkout_date and due_date and due_date < checkout_date:
            raise serializers.ValidationError({
                'due_date': 'Due date cannot be earlier than the checkout date.'
            })

        return attrs

    def create(self, validated_data):
        with transaction.atomic():
            checkout_record = super().create(validated_data)
            book = checkout_record.book
            book.status = Book.StatusChoices.CHECKED_OUT
            book.save(update_fields=['status'])
            return checkout_record

    def update(self, instance, validated_data):
        with transaction.atomic():
            was_returned = instance.returned
            checkout_record = super().update(instance, validated_data)
            if not was_returned and checkout_record.returned:
                book = checkout_record.book
                book.status = Book.StatusChoices.AVAILABLE
                book.save(update_fields=['status'])
            return checkout_record
