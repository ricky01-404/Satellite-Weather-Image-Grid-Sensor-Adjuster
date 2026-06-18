# 📡 Satellite Weather Image Grid Sensor Adjuster

A Streamlit-based weather data analysis dashboard that simulates satellite temperature sensor readings using NumPy. The application allows users to analyze temperature grids, perform sensor calibration, detect heatwave regions, and generate statistical insights through an interactive web interface.

## 🚀 Features

* Display satellite temperature data in a structured grid
* Analyze grid shape, dimensions, and size
* Extract specific rows, columns, and sub-grids using NumPy slicing
* Simulate sensor calibration using adjustable correction values
* Calculate row-wise and column-wise temperature averages
* Identify highest and lowest temperature readings
* Detect heatwave locations based on a user-defined threshold
* Count total heatwave regions
* Interactive dashboard built with Streamlit

## 🛠️ Technologies Used

* Python
* Streamlit
* NumPy
* Pandas

## 📂 Project Structure

```text
project/
│
├── satellite.py
├── requirements.txt
└── README.md
```

## 📊 Dataset

The project uses a sample 4×4 satellite temperature grid:

```python
[
    [28, 30, 31, 29],
    [27, 32, 33, 30],
    [26, 31, 35, 32],
    [25, 29, 34, 31]
]
```

## ▶️ Installation

1. Clone the repository

```bash
git clone <repository-url>
```

2. Navigate to the project folder

```bash
cd satellite-weather-grid-adjuster
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Run the Streamlit application

```bash
streamlit run app.py
```

## 📈 Functionalities

### Temperature Grid Visualization

Displays satellite temperature readings in a tabular format.

### Sensor Calibration

Applies a correction factor to all temperature readings using an interactive slider.

### Regional Analysis

Computes:

* Column-wise average temperatures
* Row-wise average temperatures

### Temperature Extremes

Identifies:

* Maximum temperature
* Minimum temperature

### Heatwave Detection

Detects temperature values exceeding a user-defined threshold and calculates the total number of heatwave locations.

## 🎯 Learning Outcomes

* NumPy array creation and manipulation
* Array slicing and indexing
* Statistical analysis using NumPy
* Interactive web app development with Streamlit
* Data presentation using Pandas DataFrames

## 👨‍💻 Author

Developed as a NumPy and Streamlit data analysis project for weather data visualization and sensor calibration.
