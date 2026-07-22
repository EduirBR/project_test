from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import BooksModelViewSet

router = DefaultRouter()
router.register(r'', BooksModelViewSet, basename='book')

urlpatterns = [] + router.urls
