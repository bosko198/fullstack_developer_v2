import requests
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone

NODE_API = "http://localhost:5000"

@login_required
def add_review(request, dealer_id):
    # Fetch dealer info from Node.js
    dealer = requests.get(f"{NODE_API}/fetchDealer/{dealer_id}").json()

    if request.method == "POST":
        data = {
            "user_id": request.user.id,
            "name": request.user.username,
            "dealership": dealer_id,
            "review": request.POST.get("review"),
            "time": str(timezone.now()),
            "purchase": True if request.POST.get("purchase") else False,
            "purchase_date": request.POST.get("purchase_date"),
            "car_make": request.POST.get("car_make"),
            "car_model": request.POST.get("car_model"),
            "car_year": request.POST.get("car_year"),
        }
        # Send to Node.js
        requests.post(f"{NODE_API}/insertReview", json=data)
        return redirect("dealer_detail", dealer_id=dealer_id)

    # Fetch car makes/models from Django DB
    from cars.models import CarMake, CarModel
    car_makes = CarMake.objects.all()
    car_models = CarModel.objects.all()

    return render(request, "reviews/add_review.html", {
        "dealer": dealer,
        "car_makes": car_makes,
        "car_models": car_models
    })

def dealer_detail(request, dealer_id):
    dealer = requests.get(f"{NODE_API}/fetchDealer/{dealer_id}").json()
    dealer["id"] = dealer["_id"]

    reviews = requests.get(f"{NODE_API}/fetchReview/dealer/{dealer_id}").json()
    return render(request, "reviews/dealer_detail.html", {
        "dealer": dealer,
        "reviews": reviews
    })