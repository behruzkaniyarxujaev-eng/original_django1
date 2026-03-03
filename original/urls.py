from django.urls import path
from .views import home_page, cars_page, books_page, person_page, films_page, fruits_page

urlpatterns = [
    path('', home_page, name='home_page'),
    path('car/', cars_page, name='cars_page'),
    path('book/', books_page, name='books_page'),
    path('person/', person_page, name='person_page'),
    path('films/', films_page, name='films_page'),
    path('fruits/', fruits_page, name='fruits_page'),
]