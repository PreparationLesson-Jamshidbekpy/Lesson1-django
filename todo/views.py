from django.shortcuts import render
import random

# Create your views here.

def home(request):
    number = random.randint(1, 100)  # 1 dan 100 gacha tasodifiy son
    context = {
        "number": number,
        "text": "Salom Jamshidbek 😎"
    }
    return render (request, "todo/index.html", context = context)