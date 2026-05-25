from django.contrib import admin
from .models import Schedule


@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = (
        'number',
        'transport_type',
        'destination',
        'departure_time',
        'platform',
        'status'
    )

    list_filter = (
        'transport_type',
        'status'
    )

    search_fields = (
        'number',
        'destination'
    )