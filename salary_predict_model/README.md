# Spanish Salary Prediction

This project uses machine learning to predict the annual gross salary of Spanish workers based on demographic, employment, and company characteristics. The analysis is based on the [2022 Structure of Earnings Survey](https://ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736177025&idp=1254735976596&menu=resultados&secc=1254736195110#_tabs-1254736195110) from the National Statistics Institute (INE), with more than 240000 observations.

## Project Overview

The project consists of a machine learning workflow, from exploratory data analysis and feature engineering to model selection, hyperparameter tuning, and final evaluation.

The main objective is to investigate how an employee's annual salary can be predicted using their personal and employment characteristics.

## Highlights

- Dataset containing +240000 rows
- Compared Linear Regression, Random Forest, and XGBoost
- Used `log1p` transformation to handle the right-skewed salary distribution
- Optimized the XGBoost model using `RandomizedSearchCV`
- Obtained approximately €8.3K MAE on the test set
- Obtained median relative errors of around 20% for salaries below €100K

## Project Structure

- `data/`: Dataset used for the analysis (downloadable on the INE website).
- `notebooks/salary_prediction.ipynb`: Complete process.
- `requirements.txt`: Python dependencies.

## Setup & Installation

```bash
# Clone main repository
git clone https://github.com/DiegoRodriguezT/data-projects.git
cd data-projects

# Create and activate a virtual environment
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# Navigate to this project and install its dependencies
cd salary_prediction
pip install -r requirements.txt
```

## Usage

Start a Jupyter Notebook server and open the main notebook:
```bash
jupyter notebook notebooks/salary_prediction.ipynb
```
The notebook contains the complete analysis and can be executed entirely.
