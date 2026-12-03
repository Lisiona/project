from datetime import datetime, timedelta, timezone
import os
import requests
from dotenv import load_dotenv
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout


load_dotenv()
API_KEY = os.getenv("API_KEY")


class CityCard(QFrame):
    def __init__(self, city, selected=False, parent=None):
        super().__init__(parent)
        self.city = city
        self.selected = selected

        self.setFixedSize(260, 90)

        response = requests.get(
            f"https://api.openweathermap.org/data/2.5/weather?q={self.city}&appid={API_KEY}&units=metric&lang=uk"
        )
        data = response.json()

        temp = f"{int(data['main']['temp'])}°"
        temp_max = int(data["main"]["temp_max"])
        temp_min = int(data["main"]["temp_min"])
        minmax = f"Макс.:{temp_max}°, мін.:{temp_min}°"
        weather = data["weather"][0]["description"]
        tz_seconds = data["timezone"]
        time = datetime.now(timezone(timedelta(seconds=tz_seconds))).strftime("%H:%M")

        main_card_layout = QHBoxLayout(self)

        left_card_layout = QVBoxLayout()
        city_row_layout = QHBoxLayout()

        self.icon_label = QLabel()
        icon_path = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "static", "navigation.png")
        )
        pixmap = QPixmap(icon_path).scaled(14, 14)
        self.icon_label.setPixmap(pixmap)

        city_label = QLabel(self.city)
        time_label = QLabel(time)
        weather_label = QLabel(weather)

        city_row_layout.addWidget(self.icon_label)
        city_row_layout.addWidget(city_label)

        left_card_layout.addLayout(city_row_layout)
        left_card_layout.addWidget(time_label)
        left_card_layout.addWidget(weather_label)

        right_card_layout = QVBoxLayout()
        temp_label = QLabel(temp)
        temp_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        minmax_label = QLabel(minmax)
        minmax_label.setAlignment(Qt.AlignmentFlag.AlignRight)

        right_card_layout.addWidget(temp_label)
        right_card_layout.addWidget(minmax_label)

        main_card_layout.addLayout(left_card_layout)
        main_card_layout.addStretch()
        main_card_layout.addLayout(right_card_layout)

        if self.selected:
            self.icon_label.show()
            self.setStyleSheet("""
                CityCard {
                    background-color: gray;
                    border: 2px solid white;
                    border-radius: 8px;
                }
                QLabel {
                    color: white;
                    background-color: none;
                }
            """)
        else:
            self.icon_label.hide()
            self.setStyleSheet("""
                CityCard {
                    background-color: darkgray;
                    border-radius: 8px;
                }
                QLabel {
                    color: white;
                    background-color: none;
                }
            """)