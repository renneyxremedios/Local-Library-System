# pyrefly: ignore [missing-import]
from django.urls import path, include
# pyrefly: ignore [missing-import]
from rest_framework.routers import DefaultRouter

try:
    from .views import analytics, BookViewSet, PatronViewSet, CheckoutRecordViewSet
except ImportError:
    from views import analytics, BookViewSet, PatronViewSet, CheckoutRecordViewSet

router = DefaultRouter()
router.register(r'books', BookViewSet, basename='book')
router.register(r'patrons', PatronViewSet, basename='patron')
router.register(r'checkout-records', CheckoutRecordViewSet, basename='checkout-record')

urlpatterns = [
    path('api/analytics/', analytics, name='analytics'),
    path('api/', include(router.urls)),
]
