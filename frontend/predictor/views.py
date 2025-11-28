# predictor/views.py
import requests
from django.shortcuts import render

API_URL = "http://localhost:5000/api"

def index(request):
    prediction = None
    if request.method == "POST":
        text = request.POST.get("text", "").strip()
        if text:
            try:
                response = requests.post(f"{API_URL}/predict", json={"text": text}, timeout=10)
                if response.status_code == 200:
                    prediction = response.json().get("card")
            except:
                prediction = "Backend offline — start Node.js server"
    return render(request, "predictor/index.html", {"prediction": prediction})

def history(request):
    history = []
    try:
        response = requests.get(f"{API_URL}/history", timeout=10)
        if response.status_code == 200:
            history = response.json()
    except:
        pass
    return render(request, "predictor/history.html", {"history": history})