# 🎬 Movie Recommendation System

A web application built using **Django** that provides personalized movie recommendations based on user preferences. Users can explore movies, get recommendations, and interact with a simple, intuitive interface.

---

## 🚀 Features

- User authentication: Sign up, login, and logout
- Movie browsing with search functionality
- Personalized movie recommendations
- Environment variable management using `.env`
- Database integration 
- Responsive and clean UI

---

## 🛠️ Installation & Setup

Used fast api for the recommendation system\
For databse please visit tmdb movie database

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/movie-recommendation.git
cd movie-recommendation


```
### 2. Create a virtual environment
```
python -m venv venv
```

### 3. Activate the virtual environment

```
# windows
venv\Scripts\activate

# mac/linux
source venv/bin/activate
```

### 4. Install dependencies
```
pip install -r requirements.txt
```

### 6. Run migrations
```
python manage.py migrate
```
### 8. Run the development server
```
python manage.py runserver
