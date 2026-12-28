# BMI Calculator - Health Analytics Dashboard

## Project Overview

The BMI Calculator is a Python-based desktop application that calculates Body Mass Index (BMI), stores user records, and presents health analytics through interactive charts.

The project demonstrates practical implementation of Python programming, GUI development, database integration, input validation, and data analytics.

## Objectives

- Calculate BMI using weight and height.
- Classify BMI according to standard adult BMI categories.
- Store BMI records in an SQLite database.
- Display BMI analytics through charts.
- Export BMI history to CSV.
- Provide an easy-to-use graphical interface.

## Features

- User-friendly graphical interface.
- BMI calculation with input validation.
- Automatic BMI category classification.
- SQLite database integration.
- View and manage BMI history.
- Delete individual records.
- Clear all history.
- Visual analytics using Matplotlib.
- Export records to CSV.

## BMI Classification

| BMI Range | Category |
|---|---|
| Below 18.5 | Underweight |
| 18.5-24.9 | Normal weight |
| 25.0-29.9 | Overweight |
| 30.0 and above | Obesity |

Note: These are standard adult BMI categories. BMI is a screening measure, not a medical diagnosis.

## Technologies Used

- Python
- CustomTkinter
- SQLite
- Matplotlib
- Pillow
- CSV

## Project Structure

```text
Python-Task2-BMICalculator/
â”‚
â”œâ”€â”€ main.py
â”œâ”€â”€ bmi_calculator.py
â”œâ”€â”€ database.py
â”œâ”€â”€ charts.py
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ README.md
â”œâ”€â”€ .gitignore
â”‚
â””â”€â”€ screenshots/
    â”œâ”€â”€ 01_dashboard.png
    â”œâ”€â”€ 02_bmi_result.png
    â”œâ”€â”€ 03_bmi_analytics.png
    â””â”€â”€ 04_csv_export.png
```

## Installation and Setup

### 1. Navigate to the project folder

```bash
cd Python-Task2-BMICalculator
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python main.py
```

## BMI Calculation Formula

BMI = Weight (kg) / Height (m)Â²

Example:

- Weight: 65 kg
- Height: 170 cm
- BMI: 22.49
- Category: Normal weight

## Module Description

| File | Description |
|---|---|
| main.py | Main GUI application |
| bmi_calculator.py | BMI calculation and classification |
| database.py | SQLite database operations |
| charts.py | BMI analytics and chart generation |
| requirements.txt | Project dependencies |

## Application Screenshots

The `screenshots` folder contains:

1. Application Dashboard
2. BMI Calculation Result
3. BMI Analytics
4. CSV Export

## Future Enhancements

- User authentication.
- BMI history filtering.
- PDF report generation.
- Additional health analytics.
- Personalized health recommendations.

## Internship Information

**Internship:** Oasis Infobyte AICTE SIP - January 2027  
**Track:** Python Programming  
**Task:** Task 2 - BMI Calculator

## Author

Gurram Surya Rushimita

## Disclaimer

This application is developed for educational purposes. BMI is a general screening measure and should not be used as the sole indicator of an individual's health.
