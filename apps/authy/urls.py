from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import APIViewTest, ProtectedAPIView, RegisterUserAPIview,VeryProtectedAPIView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

router = DefaultRouter()

urlpatterns = [
    path('login', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('register', RegisterUserAPIview.as_view()),
    path('token/refresh', TokenRefreshView.as_view(), name='token_refresh'),
    path('test', APIViewTest.as_view(), name='api-view-test'),
    path('protected', ProtectedAPIView.as_view(), name='protected-api-view'),
    path('vprotected', VeryProtectedAPIView.as_view(), name='vprotected-api-view'),
] + router.urls