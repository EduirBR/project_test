from django.urls import path, include

urlpatterns = [
    path('api/school/', include('apps.school.urls')),
    path('api/books/', include('apps.books.urls')),
    path('api/authy/', include('apps.authy.urls')),
]
