from django.http import JsonResponse


def command_center_status(request):
    return JsonResponse({
        "command_center": "NTC Remote Command Center",
        "status": "online",
        "active_units": 6,
        "alerts": 1,
    })