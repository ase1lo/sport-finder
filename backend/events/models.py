from django.conf import settings
from django.db import models


User = settings.AUTH_USER_MODEL


SPORT_CHOICES = [
    ("football", "Футбол"),
    ("basketball", "Баскетбол"),
    ("volleyball", "Волейбол"),
    ("tennis", "Теннис"),
    ("gym", "Тренировка"),
    ("other", "Другое"),
]


class Profile(models.Model):
    """
    Профиль пользователя.
    Расширяет стандартную модель User.
    """
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile"
    )
    city = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    role = models.CharField(
        max_length=20,
        choices=[
            ("player", "Игрок"),
            ("organizer", "Организатор"),
        ],
        default="player"
    )

    def __str__(self):
        return f"{self.user} ({self.role})"




class Sport(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Event(models.Model):
    """
    Спортивное мероприятие: игра, турнир, тренировка
    """
    organizer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="organized_events"
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    sport = models.ForeignKey(
        Sport,
        on_delete=models.CASCADE,
        related_name="events"
    )
    city = models.CharField(max_length=100)
    address = models.CharField(max_length=255, blank=True)

    start_time = models.DateTimeField()
    end_time = models.DateTimeField()

    capacity = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="Максимальное количество участников"
    )
    price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    is_public = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.title} ({self.city})"

    @property
    def slots_left(self):
        """
        Сколько свободных мест осталось
        """
        if self.capacity is None:
            return None
        confirmed = self.registrations.filter(
            status="confirmed"
        ).count()
        return max(self.capacity - confirmed, 0)


class Registration(models.Model):
    """
    Запись пользователя на мероприятие
    """
    STATUS_CHOICES = [
        ("pending", "Ожидает"),
        ("confirmed", "Подтверждена"),
        ("canceled", "Отменена"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="registrations"
    )
    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="registrations"
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "event")

    def __str__(self):
        return f"{self.user} → {self.event} ({self.status})"


class Team(models.Model):
    """
    Спортивная команда
    """
    name = models.CharField(max_length=150)
    city = models.CharField(max_length=100, blank=True)
    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="created_teams"
    )
    members = models.ManyToManyField(
        User,
        through="TeamMember",
        related_name="teams"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class TeamMember(models.Model):
    """
    Связь пользователь — команда
    """
    team = models.ForeignKey(Team, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    joined_at = models.DateTimeField(auto_now_add=True)
    is_captain = models.BooleanField(default=False)

    class Meta:
        unique_together = ("team", "user")

    def __str__(self):
        return f"{self.user} in {self.team}"
