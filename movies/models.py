from django.db import models
from django.contrib.auth.models import User

class Movie(models.Model):
    adult = models.BooleanField()
    genres = models.JSONField()  
    movie_id = models.IntegerField(primary_key=True) 
    original_language = models.CharField(max_length=5)
    original_title = models.CharField(max_length=255)
    overview = models.TextField()
    release_date = models.DateField()
    vote_average = models.FloatField()
    vote_count = models.IntegerField()
    poster_path = models.URLField(max_length=500, blank=True, null=True) 
    backposter_path = models.URLField(max_length=500, blank=True, null=True)

    class Meta:
        db_table = "movies"


class Casts(models.Model):
    movie = models.OneToOneField(Movie, on_delete=models.CASCADE, related_name="cast")
    actors = models.JSONField(default=list)           
    actors_profile = models.JSONField(default=list)  
    director = models.TextField()
    director_profile = models.JSONField(default=list) 

    class Meta:
        db_table = 'casts'



class Review(models.Model):
    movie = models.ForeignKey(Movie, related_name="reviews", on_delete=models.CASCADE, db_column="movie_id")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "reviews"

class Bookmark(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bookmarks")
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="bookmarks")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'movie')  # prevent duplicate bookmarks

    def __str__(self):
        return f"{self.user.username} -> {self.movie.original_title}"