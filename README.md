# Salary Prediction Using Linear Regression

## Project Overview

This project predicts salary based on years of experience
using a Simple Linear Regression model.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib

## Dataset

Salary_dataset.csv

Input Feature:
- YearsExperience

Target Variable:
- Salary

## Machine Learning Algorithm

Simple Linear Regression

Equation:

Salary = Intercept + Coefficient × YearsExperience

## Model Training

The model is trained using scikit-learn's
LinearRegression algorithm.

## Model Evaluation

The model is evaluated using the R² score
on the training dataset.

## Prediction

The model predicts salary for 12 years
of experience.

## Model Saving

The trained model is saved as model.pkl
using joblib.

## Future Enhancements

- Create a FastAPI application.
- Test model predictions.
- Containerize the application using Docker.
- Implement CI/CD using GitHub Actions.
- Deploy the model.