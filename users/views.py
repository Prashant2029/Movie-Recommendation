from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from users.forms import UserForm, LoginForm
from movies.models import Bookmark
from django.contrib import messages
import ast
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.contrib.auth.tokens import default_token_generator
from django.urls import reverse
# Create your views here.
def register(request):
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserForm()
    
    return render(request, 'users/signup.html', {'form': form})
    
def login_user(request):
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                messages.error(request, "Invalid username or password")
    else:
        form = LoginForm()
    
    return render(request, 'users/login.html', {"form": form})

def logout_view(request):
    logout(request)  
    return redirect('home')  

def profile(request):
    bookmarks = Bookmark.objects.filter(user=request.user).select_related('movie')
    movies = [b.movie for b in bookmarks]

    genres = []
    for movie in movies:
        try:
            movie_genres = ast.literal_eval(movie.genres)  # safely turn string → Python list
            genres.extend(movie_genres)
        except Exception as e:
            print("ERROR parsing genres:", e, movie.genres)

    # remove duplicates
    genres = list(set(genres))

    user = request.user
    context = {
        'username': user.username,
        'first_name': user.first_name,
        'last_name': user.last_name,
        'email': user.email,
        'movies': movies,
        'genres': genres
        }

    return render(request, 'users/profile.html', context)


