# pyrefly: ignore [missing-import]
from django.urls import path, include
# pyrefly: ignore [missing-import]
from rest_framework.routers import DefaultRouter

try:
    from .views import (
        analytics,
        student_active_checkouts,
        BookViewSet,
        BorrowerViewSet,
        CheckoutRecordViewSet,
    )
except ImportError:
    from views import (
        analytics,
        student_active_checkouts,
        BookViewSet,
        BorrowerViewSet,
        CheckoutRecordViewSet,
    )

router = DefaultRouter()
router.register(r'books', BookViewSet, basename='book')
router.register(r'borrowers', BorrowerViewSet, basename='borrower')
router.register(r'checkout-records', CheckoutRecordViewSet, basename='checkout-record')

urlpatterns = [
    path('api/analytics/', analytics, name='analytics'),
    path('api/students/<int:student_id>/active-checkouts/', student_active_checkouts, name='student-active-checkouts'),
    path('api/', include(router.urls)),
]
