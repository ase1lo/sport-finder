from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import (
    Profile,
    Event,
    Registration,
    Team,
    Sport,
)
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import get_user_model
from .models import Profile
from .models import Registration

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "username", "email")


class ProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Profile
        fields = "__all__"


class EventSerializer(serializers.ModelSerializer):
    organizer = UserSerializer(read_only=True)
    slots_left = serializers.ReadOnlyField()

    class Meta:
        model = Event
        fields = "__all__"
        read_only_fields = ("organizer", "created_at")


class RegistrationSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    event_id = serializers.PrimaryKeyRelatedField(
        queryset=Event.objects.all(),
        source="event",
        write_only=True
    )

    class Meta:
        model = Registration
        fields = (
            "id",
            "user",
            "event_id",
            "status",
            "created_at",
        )
        read_only_fields = ("status", "created_at")


class TeamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Team
        fields = "__all__"



User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        validators=[validate_password]
    )
    role = serializers.ChoiceField(
        choices=[("player", "Игрок"), ("organizer", "Организатор")]
    )

    class Meta:
        model = User
        fields = ("username", "email", "password", "role")

    def create(self, validated_data):
        role = validated_data.pop("role")
        user = User.objects.create_user(**validated_data)
        Profile.objects.create(user=user, role=role)
        return user


class RegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Registration
        fields = "__all__"
        read_only_fields = ("user",)



class SportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sport
        fields = ["id", "name"]
