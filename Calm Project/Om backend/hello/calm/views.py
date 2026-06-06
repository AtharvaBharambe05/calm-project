from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login




# Create your views here.
def home(request):
    blogs = BlogPost.objects.all()

    context = {
        'blogs': blogs
    }
    return render(request, 'index.html', context)

def loginPage(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # Redirect to a success page or any other desired page
            return redirect('home')
    return render(request, 'login.html')

def registerPage(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        
        # Create a new user instance
        new_user = User(username=username, email=email)
        new_user.set_password(password)
        new_user.save()
    return render(request, 'register.html')

def blogsPage(request):
    blogs = BlogPost.objects.all()

    context = {
        'blogs': blogs
    }
    return render(request, 'blogs.html', context)

def blogViewPage(request, id):
    blogs = BlogPost.objects.get(id=id)

    context = {
        'blogs': blogs
    }
    return render(request, 'blog_view.html', context)

def contactPage(request):
    return render(request, 'contact.html')



def doctorViewPage(request, id):
    doctor = DoctorPost.objects.get(id=id)
    context = {
        'doctor': doctor
    }
    return render(request, 'doctor_view.html', context)

def doctorPage(request):
    doctors = DoctorPost.objects.all()
    context = {
        'doctors': doctors
    }
    return render(request, 'doctor.html', context)

def gameViewPage(request, id):
    game = GamePost.objects.get(id=id)
    context = {
        'game': game
    }
    return render(request, 'game_view.html', context)

def gamePage(request):
    games = GamePost.objects.all()
    context = {
        'games': games
    }
    return render(request, 'games.html', context)

def musicPage(request):
    return render(request, 'music.html')

def yogaClassPage(request, yoga_type, id):
    first_vid = YogaVideos.objects.get(id=id)
    yoga = YogaVideos.objects.filter(yoga_type=yoga_type)

    context = {
        'yoga_vid': yoga,
        'main_vid': first_vid
    }

    return render(request, 'yoga_class.html', context)


def yogaPage(request):
    yogaType = YogaType.objects.all()
    context = {'yogaType': yogaType}

    if yogaType.exists():
        first_yoga_type_id = yogaType[0].id
        first_yoga_video = YogaVideos.objects.filter(yoga_type=first_yoga_type_id).first()
        context['first_yoga_video'] = first_yoga_video

    return render(request, 'yoga.html', context)

def aboutPage(request):
    return render(request, 'about.html')


def flappyGame(request):
    return render(request, 'flappy_game.html')
    
def snakeGame(request):
    return render(request, 'snake_game.html')
    
def spaceGame(request):
    return render(request, 'space_game.html')
    
def mazeGame(request):
    return render(request, 'maze_game.html')
    
def memoryGame(request):
    return render(request, 'memory_game.html')
