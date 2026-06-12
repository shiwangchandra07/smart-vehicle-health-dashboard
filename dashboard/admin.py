from django.contrib import admin
from .models import Vehicle, HealthData


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ("name", "reg_number")


@admin.register(HealthData)
class HealthDataAdmin(admin.ModelAdmin):
    list_display = ("vehicle", "engine_temp", "fuel_level", "battery_voltage", "tyre_pressure", "speed", "timestamp")
    list_filter = ("vehicle",)
