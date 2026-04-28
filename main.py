import sys
import json
import os
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QComboBox, 
                             QDoubleSpinBox, QPushButton, QTableWidget, 
                             QTableWidgetItem, QMessageBox, QHeaderView)

class MovieLibrary(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Movie Library")
        self.resize(800, 600)
        self.data_file = "movies.json"
        self.movies = self.load_data()
        
        self.init_ui()
        self.update_table(self.movies)

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # --- Форма ввода ---
        form_layout = QHBoxLayout()
        self.title_input = QLineEdit(placeholderText="Название")
        self.genre_input = QComboBox()
        self.genre_input.addItems(["Все", "Боевик", "Комедия", "Драма", "Ужасы", "Фантастика"])
        self.year_input = QLineEdit(placeholderText="Год (число)")
        self.rating_input = QDoubleSpinBox()
        self.rating_input.setRange(0, 10)
        self.rating_input.setSingleStep(0.1)

        form_layout.addWidget(self.title_input)
        form_layout.addWidget(self.genre_input)
        form_layout.addWidget(self.year_input)
        form_layout.addWidget(QLabel("Рейтинг:"))
        form_layout.addWidget(self.rating_input)

        add_btn = QPushButton("Добавить фильм")
        add_btn.clicked.connect(self.add_movie)
        form_layout.addWidget(add_btn)
        main_layout.addLayout(form_layout)

        # --- Фильтрация ---
        filter_layout = QHBoxLayout()
        self.filter_genre = QComboBox()
        self.filter_genre.addItems(["Все жанры", "Боевик", "Комедия", "Драма", "Ужасы", "Фантастика"])
        self.filter_year = QLineEdit(placeholderText="Фильтр по году")
        filter_btn = QPushButton("Применить фильтр")
        filter_btn.clicked.connect(self.apply_filter)

        filter_layout.addWidget(QLabel("Фильтр:"))
        filter_layout.addWidget(self.filter_genre)
        filter_layout.addWidget(self.filter_year)
        filter_layout.addWidget(filter_btn)
        main_layout.addLayout(filter_layout)

        # --- Таблица ---
        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["Название", "Жанр", "Год", "Рейтинг"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        main_layout.addWidget(self.table)

    def add_movie(self):
        title = self.title_input.text().strip()
        genre = self.genre_input.currentText()
        year = self.year_input.text().strip()
        rating = self.rating_input.value()

        # Валидация
        if not title or not year:
            QMessageBox.warning(self, "Ошибка", "Заполните название и год!")
            return
        if not year.isdigit():
            QMessageBox.warning(self, "Ошибка", "Год должен быть числом!")
            return

        movie = {"title": title, "genre": genre, "year": int(year), "rating": rating}
        self.movies.append(movie)
        self.save_data()
        self.apply_filter() # Обновляем таблицу с учетом текущих фильтров
        
        self.title_input.clear()
        self.year_input.clear()

    def apply_filter(self):
        genre_f = self.filter_genre.currentText()
        year_f = self.filter_year.text().strip()

        filtered = self.movies
        if genre_f != "Все жанры":
            filtered = [m for m in filtered if m['genre'] == genre_f]
        if year_f.isdigit():
            filtered = [m for m in filtered if m['year'] == int(year_f)]

        self.update_table(filtered)

    def update_table(self, data):
        self.table.setRowCount(0)
        for movie in data:
            row = self.table.rowCount()
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(movie['title']))
            self.table.setItem(row, 1, QTableWidgetItem(movie['genre']))
            self.table.setItem(row, 2, QTableWidgetItem(str(movie['year'])))
            self.table.setItem(row, 3, QTableWidgetItem(str(movie['rating'])))

    def save_data(self):
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.movies, f, ensure_ascii=False, indent=4)

    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return []

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MovieLibrary()
    window.show()
    sys.exit(app.exec())
