from django.db import models


class Vehicle(models.Model):
    name = models.CharField(max_length=100)
    reg_number = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.name} ({self.reg_number})"


class HealthData(models.Model):
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, related_name="health_records")
    engine_temp = models.FloatField(help_text="in Celsius")
    fuel_level = models.FloatField(help_text="in %")
    battery_voltage = models.FloatField(help_text="in V")
    tyre_pressure = models.FloatField(help_text="in PSI")
    speed = models.FloatField(help_text="in km/h")
    timestamp = models.DateTimeField(auto_now_add=True)

    def get_status(self):
        if self.engine_temp > 100 or self.battery_voltage < 11.5 or self.fuel_level < 10:
            return "Critical"
        elif self.engine_temp > 90 or self.tyre_pressure < 28:
            return "Warning"
        return "Normal"

    def __str__(self):
        return f"{self.vehicle.name} @ {self.timestamp}"
