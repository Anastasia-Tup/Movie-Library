import tkinter as tk
from tkinter import ttk, messagebox
import json

FILE_NAME = "movies.json"


class MovieLibrary:
    def __init__(self, root):
        self.root = root
        self.root.title("Movie Library")
        self.root.geometry("750x500")

        self.movies = []

        tk.Label(root, text="Название").grid(row=0, column=0, padx=5, pady=5)
        self.title_entry = tk.Entry(root)
        self.title_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(root, text="Жанр").grid(row=1, column=0, padx=5, pady=5)
        self.genre_entry = tk.Entry(root)
        self.genre_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(root, text="Год выпуска").grid(row=2, column=0, padx=5, pady=5)
        self.year_entry = tk.Entry(root)
        self.year_entry.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(root, text="Рейтинг (0-10)").grid(row=3, column=0, padx=5, pady=5)
        self.rating_entry = tk.Entry(root)
        self.rating_entry.grid(row=3, column=1, padx=5, pady=5)

        tk.Button(root, text="Добавить фильм", command=self.add_movie).grid(
            row=4, column=0, columnspan=2, pady=10
        )

        tk.Label(root, text="Фильтр по жанру").grid(row=5, column=0, padx=5, pady=5)
        self.filter_genre = tk.Entry(root)
        self.filter_genre.grid(row=5, column=1, padx=5, pady=5)

        tk.Label(root, text="Фильтр по году").grid(row=6, column=0, padx=5, pady=5)
        self.filter_year = tk.Entry(root)
        self.filter_year.grid(row=6, column=1, padx=5, pady=5)

        tk.Button(root, text="Фильтровать", command=self.filter_movies).grid(row=7, column=0, pady=10)
        tk.Button(root, text="Показать все", command=self.show_all).grid(row=7, column=1, pady=10)

        self.tree = ttk.Treeview(
            root,
            columns=("Title", "Genre", "Year", "Rating"),
            show="headings",
            height=12
        )

        self.tree.heading("Title", text="Название")
        self.tree.heading("Genre", text="Жанр")
        self.tree.heading("Year", text="Год")
        self.tree.heading("Rating", text="Рейтинг")
        self.tree.grid(row=8, column=0, columnspan=2, padx=10, pady=10)

        self.load_data()

    def validate_input(self, year, rating):
        try:
            year = int(year)
            if year < 1888 or year > 2100:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Ошибка",
                "Год должен быть числом в диапазоне 1888-2100"
            )
            return False

        try:
            rating = float(rating)
            if rating < 0 or rating > 10:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Ошибка",
                "Рейтинг должен быть от 0 до 10"
            )
            return False

        return True

    def add_movie(self):
        title = self.title_entry.get().strip()
        genre = self.genre_entry.get().strip()
        year = self.year_entry.get().strip()
        rating = self.rating_entry.get().strip()

        if not title or not genre:
            messagebox.showerror("Ошибка", "Заполните все поля")
            return

        if not self.validate_input(year, rating):
            return

        movie = {
            "title": title,
            "genre": genre,
            "year": int(year),
            "rating": float(rating)
        }

        self.movies.append(movie)
        self.save_data()
        self.update_table(self.movies)

        self.title_entry.delete(0, tk.END)
        self.genre_entry.delete(0, tk.END)
        self.year_entry.delete(0, tk.END)
        self.rating_entry.delete(0, tk.END)

    def get_filtered_movies(self):
        genre = self.filter_genre.get().lower().strip()
        year = self.filter_year.get().strip()

        filtered = self.movies

        if genre:
            filtered = [m for m in filtered if m["genre"].lower() == genre]

        if year:
            try:
                year = int(year)
                filtered = [m for m in filtered if m["year"] == year]
            except ValueError:
                messagebox.showerror("Ошибка", "Год фильтра должен быть числом")
                return []

        return filtered

    def filter_movies(self):
        self.update_table(self.get_filtered_movies())

    def show_all(self):
        self.update_table(self.movies)

    def update_table(self, movies):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for movie in movies:
            self.tree.insert(
                "",
                tk.END,
                values=(movie["title"], movie["genre"], movie["year"], movie["rating"])
            )

    def save_data(self):
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(self.movies, file, indent=4, ensure_ascii=False)

    def load_data(self):
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as file:
                self.movies = json.load(file)
                self.update_table(self.movies)
        except (FileNotFoundError, json.JSONDecodeError):
            self.movies = []


if __name__ == "__main__":
    root = tk.Tk()
    app = MovieLibrary(root)
    root.mainloop()
