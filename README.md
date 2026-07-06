# 🏎️ F1 Race Performance Analysis using FastF1

## Overview

This project analyzes Charles Leclerc's 2024 Formula 1 season using the FastF1 API. It collects official race data, performs exploratory data analysis (EDA), visualizes race performance, and builds a baseline machine learning model to predict race finishing position.

The project was built to practice working with real-world datasets using Python, Pandas, NumPy, Matplotlib, and Scikit-learn.

---

## Features

- 📊 Automatically collects official Formula 1 race data using FastF1
- 🗂️ Builds a structured dataset for Charles Leclerc's 2024 season
- 📈 Performs exploratory data analysis using Pandas
- 📉 Visualizes qualifying position vs race finish
- 📊 Shows the distribution of position changes across races
- 🤖 Trains a Linear Regression model to predict finishing position
- 📏 Evaluates the model using MAE, MSE, and R² Score

---

## Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- FastF1 API

---

## Dataset

The dataset contains one row for each Grand Prix in the 2024 Formula 1 season.

### Features collected

- Race Name
- Country
- Grid Position
- Finish Position
- Position Change
- Points
- Average Lap Time
- Fastest Lap Time
- Laps Completed

---

## Project Workflow

1. Retrieve official race data using the FastF1 API.
2. Build a structured CSV dataset.
3. Perform exploratory data analysis.
4. Visualize race performance using Matplotlib.
5. Train a Linear Regression model.
6. Evaluate model performance.

---

## Visualizations

### Qualifying Position vs Race Finish

![Scatter Plot](scatter_plot.png)

### Distribution of Position Changes

![Histogram](histogram.png)

---

## Machine Learning Model

**Model Used**

- Linear Regression

### Input Features

- Grid Position
- Average Lap Time
- Fastest Lap Time
- Laps Completed

### Target

- Finish Position

### Evaluation Metrics

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- R² Score

---

## Key Findings

- Charles Leclerc generally maintains or gains positions during races.
- Grid position shows a positive relationship with finishing position.
- The Abu Dhabi Grand Prix stands out as a significant outlier, with Leclerc gaining 16 positions (P19 → P3).
- The Linear Regression model provides a useful baseline but has limited predictive performance due to the small dataset and the complexity of Formula 1 race outcomes.

---

## Future Improvements

- Expand the dataset to multiple Formula 1 seasons.
- Include data for all drivers.
- Compare multiple machine learning models such as Random Forest and XGBoost.
- Include additional race variables such as tyre strategy, weather conditions, safety cars, and pit stops.
- Build an interactive dashboard using Streamlit.

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Running the Project

### Build the dataset

```bash
python build_dataset.py
```

### Analyze the data

```bash
python analyze_data.py
```

### Train the model

```bash
python train_model.py
```

---

## Repository Structure

```
.
├── analyze_data.py
├── build_dataset.py
├── train_model.py
├── leclerc_2024.csv
├── scatter_plot.png
├── histogram.png
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Author

**Amrita Kulkarni**

Electronics and Communication Engineering  
Manipal Institute of Technology, Bengaluru

---

## Acknowledgements

- FastF1
- Formula 1
- Scikit-learn