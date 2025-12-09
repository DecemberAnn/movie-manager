from utils import load_movies, save_movies, search_movies

def list_movies():
    movies = load_movies()
    return movies

def add_movie(title, year):
    movies = load_movies()
    movies.append({"title": title, "year": int(year)})
    save_movies(movies)

def delete_movie(index):
    movies = load_movies()
    if 0 <= index < len(movies):
        removed = movies.pop(index)
        save_movies(movies)
        return removed
    else:
        raise IndexError("Movie index out of range")

def edit_movie(index, title=None, year=None):
    movies = load_movies()
    if title:
        movies[index]["title"] = title
    if year:
        movies[index]["year"] = int(year)
    save_movies(movies)

def search(keyword):
    movies = load_movies()
    return search_movies(movies, keyword)
