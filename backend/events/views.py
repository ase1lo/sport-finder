from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import get_user_model
from .serializers import RegisterSerializer
from .models import Event, Registration, Team
from .serializers import (
    EventSerializer,
    RegistrationSerializer,
    TeamSerializer,
)
from rest_framework.exceptions import PermissionDenied
from rest_framework.decorators import action
from .models import Registration
from .serializers import RegistrationSerializer
from rest_framework.viewsets import ModelViewSet
from .models import Event, Sport
from .serializers import EventSerializer, SportSerializer


class IsOrganizerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.organizer == request.user


from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied

from .models import Event, Registration
from .serializers import EventSerializer, RegistrationSerializer
from .permissions import IsOrganizerOrReadOnly


class EventViewSet(viewsets.ModelViewSet):
    serializer_class = EventSerializer
    permission_classes = [
        permissions.IsAuthenticatedOrReadOnly,
        IsOrganizerOrReadOnly,
    ]

    # 🔹 Базовый queryset
    def get_queryset(self):
        queryset = Event.objects.all().order_by("-start_time")

        sport = self.request.query_params.get("sport")
        city = self.request.query_params.get("city")

        if sport:
            queryset = queryset.filter(sport_id=sport)

        if city:
            queryset = queryset.filter(city__icontains=city)

        return queryset

    # 🔹 Создание мероприятия — ТОЛЬКО ОРГАНИЗАТОР
    def perform_create(self, serializer):
        user = self.request.user

        if user.profile.role != "organizer":
            raise PermissionDenied("Только организатор может создавать мероприятия")

        serializer.save(organizer=user)

    # 🔹 Регистрация на мероприятие — ТОЛЬКО ИГРОК
    @action(
        detail=True,
        methods=["post"],
        permission_classes=[permissions.IsAuthenticated],
    )
    def register(self, request, pk=None):
        event = self.get_object()
        user = request.user

        if user.profile.role != "player":
            raise PermissionDenied("Только игроки могут записываться на мероприятия")

        # Проверка вместимости
        if event.capacity is not None:
            registered_count = Registration.objects.filter(event=event).count()
            if registered_count >= event.capacity:
                return Response(
                    {"detail": "Свободных мест нет"},
                    status=status.HTTP_400_BAD_REQUEST
                )

        # Проверка на повторную регистрацию
        if Registration.objects.filter(user=user, event=event).exists():
            return Response(
                {"detail": "Вы уже зарегистрированы"},
                status=status.HTTP_400_BAD_REQUEST
            )

        registration = Registration.objects.create(
            user=user,
            event=event,
            status="confirmed"
        )

        return Response(
            RegistrationSerializer(registration).data,
            status=status.HTTP_201_CREATED
        )





class TeamViewSet(viewsets.ModelViewSet):
    queryset = Team.objects.all()
    serializer_class = TeamSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

User = get_user_model()


class RegisterView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            {"detail": "Пользователь создан"},
            status=status.HTTP_201_CREATED
        )

class SportViewSet(ModelViewSet):
    queryset = Sport.objects.all()
    serializer_class = SportSerializer
