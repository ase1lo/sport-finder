from django.contrib import admin
from .models import (
    Profile,
    Event,
    Registration,
    Team,
    TeamMember,
    Sport,
)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role", "city")
    search_fields = ("user__username", "city")


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "sport", "city", "start_time", "organizer")
    list_filter = ("sport", "city")
    search_fields = ("title", "city")


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ("user", "event", "status", "created_at")
    list_filter = ("status",)


admin.site.register(Team)
admin.site.register(TeamMember)
admin.site.register(Sport)