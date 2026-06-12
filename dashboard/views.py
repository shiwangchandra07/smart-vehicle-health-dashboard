from django.shortcuts import render, get_object_or_404
from .models import Vehicle, HealthData


def dashboard_home(request):
    vehicles = Vehicle.objects.all()
    return render(request, "dashboard/home.html", {"vehicles": vehicles})


def vehicle_detail(request, vehicle_id):
    vehicle = get_object_or_404(Vehicle, id=vehicle_id)
    records = vehicle.health_records.order_by("-timestamp")[:20]
    latest = records.first()
    return render(request, "dashboard/detail.html", {
        "vehicle": vehicle,
        "records": records,
        "latest": latest,
        "status": latest.get_status() if latest else "No Data"
    })
