from django.shortcuts import render, redirect
from .models import *
import random

# Create your views here.
RANDOM_NO = "".join(str(random.randint(1, 9)) for _ in range(4))


def signup(request):
    if request.method == "POST":
        UserDetails.objects.create(
            user_name=request.POST['name'],
            email=request.POST['email'],
            password=request.POST['password'],
            age=request.POST['age']
        )
        return redirect('/')
    return render(request, 'signup.html')

def login_view(request):
    if request.method == "POST":
        user = UserDetails.objects.filter(
            user_name=request.POST['name'],
            password=request.POST['password']
        ).first()

        if user:
            request.session['user_id'] = user.id
            return redirect('/game/')
    return render(request, 'login.html')

RANDOM_NO = "".join(str(random.randint(1, 9)) for _ in range(4))
print(RANDOM_NO)

def game(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('/')

    user = UserDetails.objects.get(id=user_id)

    print(RANDOM_NO)
    clue = ""
    
    if request.method == "POST":
        user_no = request.POST['number']
        output = ""

        for i in range(4):
            if user_no[i] == RANDOM_NO[i]:
                output += "*"
            elif user_no[i] in RANDOM_NO:
                output += "#"
            else:
                output += "_"

        UserGameRecord.objects.create(
            user=user,
            input=user_no,
            output=output
        )

        if user_no == RANDOM_NO:
            UserGameHistory.objects.create(
                user=user,
                input=user_no,
                output="WIN"
            )
            clue = "🎉 YOU WIN"
        else:
            clue = output

    return render(request, 'game.html', {'clue': clue})


def tournament(request):
    return render(request, 'tournament.html')

def dashboard(request):   
    return render(request, 'dashboard.html')