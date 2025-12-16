from rest_framework.routers import DefaultRouter
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import EventViewSet, TeamViewSet, RegisterView, SportViewSet

router = DefaultRouter()
router.register(r'events', EventViewSet, basename='events')
router.register(r'sports', SportViewSet, basename='sports')
router.register(r'teams', TeamViewSet, basename='teams')


urlpatterns = [
    path("", include(router.urls)),

    # auth
    path("auth/register/", RegisterView.as_view()),
    path("auth/login/", TokenObtainPairView.as_view()),
    path("auth/refresh/", TokenRefreshView.as_view()),
]
