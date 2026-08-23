# pyrefly: ignore [missing-import]
from django.db import transaction
# pyrefly: ignore [missing-import]
from rest_framework import serializers

try:
    from .models import Book, Patron, CheckoutRecord
except ImportError:
    from models import Book, Patron, CheckoutRecord


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'


class PatronSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patron
        fields = '__all__'


class CheckoutRecordSerializer(serializers.ModelSerializer):
    book_title = serializers.CharField(source='book.title', read_only=True)
    patron_name = serializers.CharField(source='patron.name', read_only=True)

    class Meta:
        model = CheckoutRecord
        fields = [
            'id',
            'book',
            'book_title',
            'patron',
            'patron_name',
            'checkout_date',
            'due_date',
            'returned',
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
