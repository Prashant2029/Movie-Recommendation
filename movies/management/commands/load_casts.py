import pandas as pd
import json
from movies.models import Movie, Casts

df = pd.read_csv("casts.csv")

for _, row in df.iterrows():
    try:
        movie = Movie.objects.get(movie_id=int(row["id"]))
    except Movie.DoesNotExist:
        continue

    # Safely convert list-like strings to Python list
    def parse_json_list(s):
        if pd.isna(s) or s == "":
            return []
        # Replace single quotes with double quotes for JSON compatibility
        s = s.strip()
        if s.startswith("[") and s.endswith("]"):
            try:
                return json.loads(s.replace("'", '"'))
            except json.JSONDecodeError:
                return []  # fallback empty list if still invalid
        return []

    actors = parse_json_list(row["actors"])
    actors_profile = parse_json_list(row["actors_profile"])
    director_profile = parse_json_list(row["director_profile"])

    Casts.objects.update_or_create(
        movie=movie,
        defaults={
            "actors": actors,
            "actors_profile": actors_profile,
            "director": row["director"],
            "director_profile": director_profile,
        }
    )
