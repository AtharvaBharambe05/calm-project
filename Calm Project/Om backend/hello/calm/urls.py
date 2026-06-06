from django.urls import path
from .views import *
urlpatterns = [
    path('', home, name='home'),
    path('loginPage', loginPage, name='loginPage'),
    path('registerPage', registerPage, name='registerPage'),
    path('blogsPage', blogsPage, name='blogsPage'),
    path('blogViewPage/<int:id>', blogViewPage, name='blogViewPage'),
    path('contactPage', contactPage, name='contactPage'),
    path('doctorViewPage/<int:id>', doctorViewPage, name='doctorViewPage'),
    path('doctorPage', doctorPage, name='doctorPage'),
    path('gameViewPage/<int:id>', gameViewPage, name='gameViewPage'),
    path('gamePage', gamePage, name='gamePage'),
    path('musicPage', musicPage, name='musicPage'),
    path("yogaClassPage/<int:yoga_type>/<int:id>", yogaClassPage, name="yogaClassPage"),
    path("yogaPage", yogaPage, name="yogaPage"),
    path("aboutPage", aboutPage, name="aboutPage"),

    path("snakeGame", snakeGame, name="snakeGame"),
    path("mazeGame", mazeGame, name="mazeGame"),
    path("memoryGame", memoryGame, name="yogaPage"),
    path("flappyGame", flappyGame, name="flappyGame"),
    path("spaceGame", spaceGame, name="spaceGame"),



]
