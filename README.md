# 💤 Sleep and Weight Tracking System

A simple Python-based desktop application to track daily **sleep duration** and **weight** with visualization tools. Ideal for maintaining wellness and analyzing personal health trends over time.

---

## 🛠 Features

- ⏰ Log **Sleep Time** and **Wake Time** — calculates and stores sleep duration.
- ⚖️ Add daily **Weight entries** — stores data in a CSV file.
- 📊 View **Sleep Analysis** — visual pie chart of sleep quality distribution.
- 📈 See **Weight Progress** — line graph showing changes over time.
- 💾 Local storage using `.csv` files — no internet required.

---

## 📸 Screenshots

> ![overall](image.png)
![add](image-1.png)
---

## 💻 Technologies Used

- **Python 3**
- **Tkinter** – for GUI
- **Pandas** – for CSV handling
- **Matplotlib** – for data visualization

---

## 📂 Project Structure

📦 sleep_weight_tracker/
├── ui.py # Main GUI script
├── main.py # Central script that links sleep and weight modules
├── sleep.py # Handles sleep entry and plotting
├── weight.py # Handles weight entry and plotting
├── data.csv # Stores sleep data (auto-generated)
├── weight.csv # Stores weight data (auto-generated)
├── .gitignore # Git ignore rules
└── README.md # Project documentation

---

## 🚀 How to Run

1. Make sure you have Python 3 installed.
2. Clone the repository:
   ```bash
   git clone https://github.com/amjad4haca7/sleep-weight-tracker
   cd sleep-weight-tracker
   python ui.py

✅ Requirements
Python 3.x
matplotlib
pandas

You can install required packages with:
    pip install matplotlib pandas

🙋‍♂️ Author
Amjad P A
[GitHub Profile](https://github.com/amjad4haca7)

