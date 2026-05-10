from django.http import JsonResponse
from .models import Scheme

def get_recommendations(request):
    schemes = Scheme.objects.filter(recommendation="Buy")
    data = list(schemes.values())
    return JsonResponse(data, safe=False)