from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import TeacherModel
from .serializers import TeacherSerializer, TeacherReadSerializer, DataSerializer
from utils.views import CustomPaginationClass

class TeacherModelViewSet(ModelViewSet):
    queryset = TeacherModel.objects.all()
    serializer_class = TeacherSerializer

    """
    CRUD operations for TeacherModel:
    create = post -> CREATE
    
    list = get - READ - all
    retrieve = get (with id) -> READ - only

    update = put (with id) -> UDATE - all fields
    partial_update = patch (with id) -> UDATE - some fields
    
    destroy = delete (with id) -> DELETE
    """

    def list(self, request, *args, **kwargs):
        teachers = self.get_queryset()
        serializer = TeacherReadSerializer(teachers, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='action')
    def custom_action(self, request):
        data = {'hola': 'hola mundo mundial'}
        serializer = DataSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.data)
