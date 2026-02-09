import requests
from django.shortcuts import render

NODE_API = "http://localhost:5000"

def get_dealers(request):
    response = requests.get(f"{NODE_API}/fetchDealers")
    dealers = response.json()

    for d in dealers:
        d["id"] = d["_id"]

    # Filter by state if provided
    state = request.GET.get("state")
    if state:
        dealers = [d for d in dealers if d["state"] == state]

    return render(request, "dealers/dealer_list.html", {"dealers": dealers})