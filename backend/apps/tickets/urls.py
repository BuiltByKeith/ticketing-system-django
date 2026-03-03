from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter
router.register(r'', views.TicketViewSet, basename='ticket')
# '' means no extra prefix - the prefix comes from the root urls.py

urlpatterns = [
    path('', include(router.urls)),
    # Results in: /api/tickets/, /api/tickets/{id}/
]