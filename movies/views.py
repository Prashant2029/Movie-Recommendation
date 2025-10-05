from django.shortcuts import render, redirect
from movies.models import Movie, Review, Bookmark
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from rapidfuzz import process, fuzz
import requests



# Create your views here.
def home(request):
    return render(request, 'movies/index.html')

def movies_list(request):
    movies = Movie.objects.all()

    query = request.GET.get('q', '').strip()
    sort = request.GET.get('sort', 'relevance')
    year = request.GET.get('year', '')
    genre = request.GET.get('genre', '').lower()  

    suggested_title = None  

    if query:
        movies_list_data = list(movies.values('movie_id', 'original_title'))
        title_to_id = {m['original_title']: m['movie_id'] for m in movies_list_data}

        matches = process.extract(query, title_to_id.keys(), scorer=fuzz.WRatio, limit=1)
                
        if matches:
            best_match, score, _ = matches[0]

            if score >= 70:
                movies = movies.filter(original_title__icontains=best_match)
            else:
                suggested_title = best_match
                movies = movies.filter(original_title__icontains=query)


    if year:
        movies = movies.filter(release_date__year=year)

    if genre:
        movies = movies.filter(genres__icontains=genre)

    if sort == 'date':
        movies = movies.order_by('-release_date')
    elif sort == 'rating':
        movies = movies.order_by('-vote_average')
    elif sort == 'popularity':
        movies = movies.order_by('-vote_count')


    paginator = Paginator(movies, 20)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    years = list(range(2023, 2009, -1))
    all_genres = ['action', 'comedy', 'drama', 'horror', 'sci-fi', 'thriller', 'fantasy', 'animation']

    context = {
        'page_obj': page_obj,
        'query': query,
        'sort': sort,
        'year': year,
        'genre': genre,
        'years': years,
        'all_genres': all_genres,
        'suggested_title': suggested_title
    }

    return render(request, "movies/movie_list.html", context)



def movie_detail(request, movie_id):
    TMDB_IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"
    
    movie = get_object_or_404(Movie, pk=movie_id)
    cast_obj = getattr(movie, "cast", None)

    cast_list = []
    if cast_obj:
        for name, profile in zip(cast_obj.actors, cast_obj.actors_profile):
            if profile:
                profile_url = f"{TMDB_IMAGE_BASE_URL}{profile}"
            else:
                profile_url = "/static/images/placeholder.png"
            cast_list.append({"name": name, "profile": profile_url})

        directors_list = []
        for name, profile in zip(cast_obj.director.split(','), cast_obj.director_profile):
            if profile:
                profile_url = f"{TMDB_IMAGE_BASE_URL}{profile}"
            else:
                profile_url = "/static/images/placeholder.png"
            directors_list.append({"name": name, "profile": profile_url})
    else:
        directors_list = []

    if request.user.is_authenticated:
        is_bookmarked = Bookmark.objects.filter(user=request.user, movie=movie).exists()
    else:
        is_bookmarked = False

    API_URL = "http://127.0.0.1:8001/recommend"   
    API_KEY = "mysecretapikey123"                
    headers = {"X-API-Key": API_KEY}

    try:
        response = requests.get(API_URL, headers=headers, params={
            "movie_title": movie.original_title,
            "top_k": 8,
            "genre_filter": True
        })
        data = response.json()

        if "recommendations" in data:
            recommended_titles = data["recommendations"]
            recommended = Movie.objects.filter(original_title__in=recommended_titles)
        else:
            recommended = Movie.objects.exclude(pk=movie_id)[:8]
    except Exception as e:
        print("Recommendation API failed:", e)
        recommended = Movie.objects.exclude(pk=movie_id)[:8] 

    

    reviews = Review.objects.filter(movie=movie).order_by("-created_at")

    return render(request, "movies/movie_detail.html", {
        "movie": movie,
        "cast": cast_list,
        "directors": directors_list,
        "recommended": recommended,
        "reviews": reviews,
        "is_bookmarked": is_bookmarked,
    })



@login_required
def add_review(request, movie_id):
    movie = get_object_or_404(Movie, pk=movie_id)
    if request.method == "POST":
        content = request.POST.get("content")
        if content:
            Review.objects.create(movie=movie, user=request.user, content=content)
    return redirect("movie_detail", movie_id=movie.movie_id)


@login_required
def delete_review(request, pk):
    review = get_object_or_404(Review, pk=pk, user=request.user)  
    if request.method == "POST":
        review.delete()
        return redirect('movie_detail', movie_id=review.movie.movie_id)
    return render(request, 'confirm_delete.html', {'review': review})


@login_required
def toggle_bookmark(request, movie_id):
    movie = get_object_or_404(Movie, movie_id=movie_id)
    bookmark = Bookmark.objects.filter(user=request.user, movie=movie).first()

    if bookmark:
        bookmark.delete()
    else:
        Bookmark.objects.create(user=request.user, movie=movie)

    return redirect('movie_detail', movie_id=movie.movie_id)



@login_required
def my_bookmarks(request):
    bookmarks = Bookmark.objects.filter(user=request.user).select_related('movie')
    movies = [b.movie for b in bookmarks]

    context = {
        'movies': movies,
    }
    return render(request, 'movies/my_bookmarks.html', context)

