<video controls src="Car Price Prediction and 1 more page - Profile 1 - Microsoft​ Edge 2026-02-18 10-40-53.mp4" title="Title"></video># Project Title
Car Prediction App

## Problem Statement
Developed a Machine Learning-based Car Price Prediction application to estimate the resale value of used cars based on features such as age, fuel type, transmission, and kilometers driven. Implemented data preprocessing, feature engineering, and regression modeling using Scikit-Learn. Deployed the trained model as a Flask web application for real-time price prediction.

## Dataset Information
The dataset used for this project contains historical records of used car sales and their corresponding selling prices.
Publicly available Used Car Dataset (Kaggle)
Features Included

Car Name – Model of the vehicle

Year – Manufacturing year

Present Price – Current ex-showroom price (in lakhs)

Kilometers Driven – Total distance driven

Fuel Type – Petrol / Diesel / CNG

Seller Type – Dealer / Individual

Transmission – Manual / Automatic

Owner – Number of previous owners

Target Variable

Selling Price – Final resale price of the car (in lakhs)

Dataset Size

~300+ records

8+ features

Data Characteristics

Mix of numerical and categorical features

Requires encoding for categorical variables

No major missing values

Suitable for regression modeling

## Project Architecture
The Car Price Prediction App follows a structured end-to-end Machine Learning workflow, from data preprocessing to deployment.
Data Collection

Imported used car dataset

Loaded data using Pandas

Data Preprocessing

Checked and handled missing values

Encoded categorical features (Fuel Type, Transmission, Seller Type)

Feature selection and transformation
Split dataset into training and testing sets

Model Training

Trained regression model using Scikit-Learn

Evaluated performance using R² Score, MAE, and MSE

Saved trained model using Pickle

 Model Serialization

Exported trained model (model.pkl)

Saved preprocessing pipeline (if applicable)

 Web Application (Flask)

Built user interface to accept car details

Loaded trained model
Performed real-time prediction

Displayed predicted price on web page
## Tech Stack
Programming Language

Python

 Data Analysis & Processing

Pandas – Data manipulation and preprocessing

NumPy – Numerical computations

 Data Visualization

Matplotlib

Seaborn

Machine Learning
Scikit-Learn – Model building, training, and evaluation

Linear Regression

Train-Test Split

Performance Metrics (R², MAE, MSE)

 Web Framework

Flask – Backend API and web application development

Model Serialization

Pickle – Saving and loading trained model

Version Control

Git

GitHub
## EDA Insights
Exploratory Data Analysis (EDA) was performed to understand feature relationships, detect patterns, and identify factors influencing car resale prices.

## Model Performance
The trained regression model was evaluated using standard performance metrics to measure prediction accuracy and generalization capability.
## How to Run
Clone the Repository
Create Virtual Environment
Install Dependencies
Train the Model (If model file not included)
Run the Flask Application
Open in Browser
## Future This EDA helped in:
Identifying strong correlations between features and selling price

Understanding the impact of car age, fuel type, and mileage on resale value

Selecting the most relevant features for model training

Detecting potential outliers and data inconsistencies

Improving overall model accuracy through informed feature selection

