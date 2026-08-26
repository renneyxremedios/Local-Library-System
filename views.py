# pyrefly: ignore [missing-import]
from django.db import transaction
# pyrefly: ignore [missing-import]
from django.utils import timezone
# pyrefly: ignore [missing-import]
from rest_framework import viewsets, filters, status
# pyrefly: ignore [missing-import]
from rest_framework.decorators import action, api_view
# pyrefly: ignore [missing-import]
from rest_framework.response import Response

try:
    from .models import Book, Borrower, CheckoutRecord
    from .serializers import BookSerializer, BorrowerSerializer, CheckoutRecordSerializer
except ImportError:
    from models import Book, Borrower, CheckoutRecord
    from serializers import BookSerializer, BorrowerSerializer, CheckoutRecordSerializer


@api_view(['GET'])
def analytics(request):
    """Return current library totals for the dashboard."""
    today = timezone.localdate()
    active_checkouts = CheckoutRecord.objects.filter(returned=False)

    return Response({
        'total_books': Book.objects.count(),
        'active_borrowers': Borrower.objects.count(),
        'checked_out_records': active_checkouts.count(),
        'overdue_items': active_checkouts.filter(due_date__lt=today).count(),
    })


class BookViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows books to be viewed or edited.
    """
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'author', 'isbn']
    ordering_fields = ['title', 'author', 'status']


class BorrowerViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows borrowers to be viewed or edited.
    """
    queryset = Borrower.objects.all()
    serializer_class = BorrowerSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'email']
    ordering_fields = ['name', 'membership_date']

    @action(detail=True, methods=['get'], url_path='active-checkouts')
    def active_checkouts(self, request, pk=None):
        """
        Return active checkouts for a student/borrower, flagging items within 2 days of due date.
        GET /api/borrowers/{id}/active-checkouts/
        """
        borrower = self.get_object()
        active_records = CheckoutRecord.objects.filter(
            borrower=borrower,
            returned=False
        ).select_related('book', 'borrower').order_by('due_date')

        serializer = CheckoutRecordSerializer(active_records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=True, methods=['get'], url_path='archive')
    def archive(self, request, pk=None):
        """
        Return verified returned loans for a student/borrower.
        GET /api/borrowers/{id}/archive/
        """
        borrower = self.get_object()
        archived_records = CheckoutRecord.objects.filter(
            borrower=borrower,
            returned=True
        ).select_related('book', 'borrower').order_by('-checkout_date')

        serializer = CheckoutRecordSerializer(archived_records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
def student_active_checkouts(request, student_id=None):
    """
    Return a student's active checkouts, explicitly flagging any within 2 days of their due date.
    GET /api/students/<student_id>/active-checkouts/
    """
    try:
        borrower = Borrower.objects.get(pk=student_id)
    except Borrower.DoesNotExist:
        return Response(
            {"detail": f"Student / Borrower with ID {student_id} not found."},
            status=status.HTTP_404_NOT_FOUND
        )

    active_records = CheckoutRecord.objects.filter(
        borrower=borrower,
        returned=False
    ).select_related('book', 'borrower').order_by('due_date')

    serializer = CheckoutRecordSerializer(active_records, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
def student_archive_checkouts(request, student_id=None):
    """
    Return a student's past returned checkouts once verified by the librarian.
    GET /api/students/<student_id>/archive/
    """
    try:
        borrower = Borrower.objects.get(pk=student_id)
    except Borrower.DoesNotExist:
        return Response(
            {"detail": f"Student / Borrower with ID {student_id} not found."},
            status=status.HTTP_404_NOT_FOUND
        )

    archived_records = CheckoutRecord.objects.filter(
        borrower=borrower,
        returned=True
    ).select_related('book', 'borrower').order_by('-checkout_date')

    serializer = CheckoutRecordSerializer(archived_records, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


class CheckoutRecordViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows checkout records to be viewed or edited.
    """
    queryset = CheckoutRecord.objects.select_related('book', 'borrower').all()
    serializer_class = CheckoutRecordSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['book__title', 'borrower__name']
    ordering_fields = ['checkout_date', 'due_date', 'returned']

    @action(detail=True, methods=['post'], url_path='return')
    def return_book(self, request, pk=None):
        """
        Custom action to mark a checkout record as returned and make the book available.
        POST /api/checkout-records/{id}/return/
        """
        checkout_record = self.get_object()

        if checkout_record.returned:
            return Response(
                {"detail": "This book has already been marked as returned."},
                status=status.HTTP_400_BAD_REQUEST
            )

        with transaction.atomic():
            checkout_record.returned = True
            checkout_record.save(update_fields=['returned'])

            book = checkout_record.book
            book.status = Book.StatusChoices.AVAILABLE
            book.save(update_fields=['status'])

        return Response(
            {
                "detail": f"Book '{book.title}' successfully returned.",
                "checkout_record": CheckoutRecordSerializer(checkout_record).data
            },
            status=status.HTTP_200_OK
        )
