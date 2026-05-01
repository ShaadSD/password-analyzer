from django.shortcuts import render
from .entropy import calculate_entropy, get_strength
from .hashing import hash_password
from .utils import estimate_crack_time, format_time, password_tips

def home(request):
    context = {}

    if request.method == "POST":
        password = request.POST.get("password")

        entropy = calculate_entropy(password)
        strength = get_strength(entropy)
        crack_time = format_time(estimate_crack_time(entropy))
        hashed = hash_password(password)
        tips = password_tips(password)

        context = {
            "password": password,
            "entropy": round(entropy, 2),
            "strength": strength,
            "crack_time": crack_time,
            "hash": hashed,
            "tips": tips
        }

    return render(request, "index.html", context)