from rest_framework.viewsets import ModelViewSet
from rest_framework.pagination import LimitOffsetPagination, PageNumberPagination
from .models import BooksModel
from .serializers import BooksSerializer
from utils.views import CustomPaginationClass


class BooksModelViewSet(ModelViewSet):
    queryset = BooksModel.objects.all()
    serializer_class = BooksSerializer
    pagination_class = CustomPaginationClass
