import json
import os

DATA_FILE = os.path.join('data', 'movies.json')

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
def load_movies():
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            movies = json.load(f)
        return movies
    except FileNotFoundError:
        return []

def save_movies(movies):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(movies, f, ensure_ascii=False, indent=4)

def search_movies(movies, keyword):
    keyword = keyword.lower()
    results = []

    for movie in movies:
        if keyword in movie['title'].lower():
            results.append(movie)
    return results





