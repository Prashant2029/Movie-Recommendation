from django.urls import path
from movies import views


urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home'),
    path('movies/', views.movies_list, name='movies'),
    path('movies/<int:movie_id>/', views.movie_detail, name='movie_detail'),
    path("movies/<int:movie_id>/add_review/", views.add_review, name="add_review"),
    path('review/delete/<int:pk>/', views.delete_review, name='delete_review'),
    path('bookmark/<int:movie_id>/', views.toggle_bookmark, name='toggle_bookmark'),
    path('my-list/', views.my_bookmarks, name='my_bookmarks'),




]
