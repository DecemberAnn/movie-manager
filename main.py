from utils import load_movies, save_movies, search_movies, clear_screen
import time
import tkinter as tk
from tkinter import messagebox

def print_menu():
    print('\n')
    print('╔══════════════════════════════════╗')
    print('║         Movies Management        ║')
    print('╠══════════════════════════════════╣')
    print('║ 1. Check List                    ║')
    print('║ 2. Add Movie                     ║')
    print('║ 3. Remove Movie                  ║')
    print('║ 4. Search Movie                  ║')
    print('║ 5. Edit Movie                    ║')
    print('║ 6. Exit                          ║')
    print('╚══════════════════════════════════╝')

def print_section(title):
    print("\n" + "=" * 40)
    print(f"{title}")
    print("=" * 40)

def wait(msg='Processing'):
    for _ in range(5):
        print(msg + '.', end="\r")
        time.sleep(0.3)

def list_movies(movies):
    if not movies:
        print('No Movies Found!')
        return

    for i, movie in enumerate(movies):
        print(f"{i+1}. {movie['title']} ({movie['year']})")

def add_movie(movies):
    title = input('Movie Name: ').strip()
    year = input('Movie Year: ').strip()

    if not title:
        print("Title cannot be empty!")
        return
    if not year.isdigit():
        print('Invalid Year!')
        return
    movies.append({'title': title, 'year': int(year)})
    save_movies(movies)
    print('Movie Added!')

def delete_movie(movies):
    list_movies(movies)
    choice = input('Movie number you want to delete: ')
    if not choice.isdigit():
        print('Invalid Choice!')
        return

    index = int(choice) - 1
    if 0 <= index < len(movies):
        be_delete = movies[index]
        confirm = input(f"Are you sure you want to delete '{be_delete['title']}'? (Y/N): ")
        if confirm.lower() != 'y':
            print("Cancelled.")
            return

        removed = movies.pop(index)
        save_movies(movies)
        print(f"Movie Removed:{removed['title']} ({removed['year']})")
    else:
        print('Number not exist!')

def main():
    movies = load_movies()
    clear_screen()
    while True:
        print_menu()
        choice = input('Enter your choice: ')
        if choice == '1':
            clear_screen()
            print_section("Movie List")
            wait()
            list_movies(movies)
        elif choice == '2':
            add_movie(movies)
        elif choice == '3':
            delete_movie(movies)
        elif choice == '4':
            keyword = input('Please input keyword: ')
            result = search_movies(movies, keyword)
            if not result:
                print('No movie found!')
            else:
                print('===== Search List =====')
                for movie in result:
                    print(f"{movie['title']} ({movie['year']})")
        elif choice == '5':
            if not movies:
                print('No movie to edit.')
                continue
            print('===== Movies List =====')
            for i, movie in enumerate(movies):
                print(f"{i+1}. {movie['title']} ({movie['year']})")

            try:
                index = int(input('Please enter movie index: '))
                if index - 1 < 0 or index - 1 >= len(movies):
                    print('Invalid index.')
                    continue
            except ValueError:
                print('Please enter a number.')
                continue

            movie = movies[index-1]
            print(f"Editing: {movie['title']} ({movie['year']})")
            new_title = input('New movie name (leave blank to keep original): ')
            new_year = input('Input year (leave blank to keep original): ')
            if new_title:
                movie['title'] = new_title
            if new_year.isdigit():
                movie['year'] = int(new_year)
            elif new_year != '':
                print('Invalid year, keeping original.')
            save_movies(movies)
            print('Movies updated!')

        elif choice == '6':
            print('Quit System.')
            break
        else:
            print('Please re-input.')

if __name__ == '__main__':
    main()
