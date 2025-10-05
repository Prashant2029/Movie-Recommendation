import pandas as pd
from movies.models import Movie

df = pd.read_csv('movie_data.csv')

for _, row in df.iterrows():
    Movie.objects.update_or_create(
        movie_id=int(row['id']),  # lookup field
        defaults={
            'adult': True if row['adult'] == 'True' else False,
            'genres': row['genres'],
            'original_language': row['original_language'],
            'original_title': row['original_title'],
            'overview': row['overview'],
            'release_date': row['release_date'],
            'vote_average': float(row['vote_average']),
            'vote_count': int(row['vote_count']),
            'poster_path': row['poster_path'],
            'backposter_path': row['back_poster_path'],
        }
    )
