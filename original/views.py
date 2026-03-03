from django.shortcuts import render
from .models import Cars, Books, Films, Fruits, Persons


# Create your views here.


def home_page(request):
    context = {}
    return render(request, 'asosiy.html', context)

def cars_page(request):
    car = Cars.objects.first()
    context = {
        'car': car
    }
    return render(request, 'cars.html', context)

def books_page(request):
    book = Books.objects.first()
    context = {
        'book': book
    }
    return render(request, 'books.html', context)

def person_page(request):
    person = Persons.objects.first()
    context = {
        'person': person
    }
    return render(request, 'person.html', context)

def films_page(request):
    film = Films.objects.first()
    context = {
        'film': film
    }
    return render(request, 'films.html', context)

def fruits_page(request):
    fruit = Fruits.objects.first()
    context = {
        'fruit': fruit
    }
    return render(request, 'fruits.html', context)
