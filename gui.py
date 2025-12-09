import tkinter as tk
from tkinter import messagebox, simpledialog
from movie_service import list_movies, add_movie, delete_movie, edit_movie, search

class MovieGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Movies Management System")
        self.root.geometry("500x400")

        # Listbox 顯示電影
        self.listbox = tk.Listbox(root, width=60)
        self.listbox.pack(pady=20)

        # 按鈕
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Add Movie", width=15, command=self.add_movie_gui).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Delete Movie", width=15, command=self.delete_movie_gui).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Edit Movie", width=15, command=self.edit_movie_gui).grid(row=1, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="Search Movie", width=15, command=self.search_movie_gui).grid(row=1, column=1, padx=5, pady=5)
        tk.Button(btn_frame, text="Refresh List", width=15, command=self.refresh_list).grid(row=2, column=0, columnspan=2, pady=5)

        self.refresh_list()

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        movies = list_movies()
        for i, movie in enumerate(movies):
            self.listbox.insert(tk.END, f"{i+1}. {movie['title']} ({movie['year']})")

    def add_movie_gui(self):
        title = simpledialog.askstring("Add Movie", "Movie title:")
        if not title:
            return
        year = simpledialog.askstring("Add Movie", "Movie year:")
        if not year or not year.isdigit():
            messagebox.showerror("Error", "Invalid year!")
            return
        add_movie(title, year)
        self.refresh_list()
        messagebox.showinfo("Success", "Movie added!")

    def delete_movie_gui(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "No movie selected!")
            return
        index = selection[0]
        movies = list_movies()
        movie = movies[index]
        if messagebox.askyesno("Confirm", f"Delete '{movie['title']}'?"):
            delete_movie(index)
            self.refresh_list()
            messagebox.showinfo("Success", "Movie deleted!")

    def edit_movie_gui(self):
        selection = self.listbox.curselection()
        if not selection:
            messagebox.showwarning("Warning", "No movie selected!")
            return
        index = selection[0]
        movies = list_movies()
        movie = movies[index]

        new_title = simpledialog.askstring("Edit Movie", "New title:", initialvalue=movie['title'])
        if not new_title:
            return
        new_year = simpledialog.askstring("Edit Movie", "New year:", initialvalue=str(movie['year']))
        if not new_year or not new_year.isdigit():
            messagebox.showerror("Error", "Invalid year!")
            return
        edit_movie(index, title=new_title, year=new_year)
        self.refresh_list()
        messagebox.showinfo("Success", "Movie updated!")

    def search_movie_gui(self):
        keyword = simpledialog.askstring("Search Movie", "Enter keyword:")
        if not keyword:
            return
        results = search(keyword)
        if not results:
            messagebox.showinfo("Search Result", "No movie found!")
        else:
            self.listbox.delete(0, tk.END)
            for i, movie in enumerate(results):
                self.listbox.insert(tk.END, f"{i+1}. {movie['title']} ({movie['year']})")


if __name__ == "__main__":
    root = tk.Tk()
    gui = MovieGUI(root)
    root.mainloop()
