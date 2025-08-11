from django.urls import path, include
from .views import StudentListView, StudentCreateView, StudentUpdateView, StudentDeleteView
from rest_framework import routers
from .views import StudentViewSet

app_name = 'students'

# DRF router
router = routers.DefaultRouter()
router.register(r'students', StudentViewSet, basename='student')

urlpatterns = [
    # HTML views
    path('', StudentListView.as_view(), name='list'),
    path('add/', StudentCreateView.as_view(), name='add'),
    path('<int:pk>/edit/', StudentUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', StudentDeleteView.as_view(), name='delete'),

    # API routes under /api/
    path('api/', include((router.urls, 'api'), namespace='api')),
]
