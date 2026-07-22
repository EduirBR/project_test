from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import TeacherModelViewSet

router = DefaultRouter()
router.register(r'teachers', TeacherModelViewSet, basename='teacher')
urlpatterns =[

] + router.urls