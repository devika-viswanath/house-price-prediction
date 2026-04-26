# Django House Price Prediction

This is a simple Django web application that predicts house prices using a machine learning model. Users can input housing features, and the application will return a predicted price along with the model's performance metrics.

## Features

*   **Price Prediction**: Predicts house prices based on the following input features:
    *   Longitude
    *   Latitude
    *   Housing Median Age
    *   Total Rooms
    *   Total Bedrooms
*   **Machine Learning Model**: Utilizes a `RandomForestRegressor` model from Scikit-learn for prediction.
*   **Model Evaluation**: Displays key performance metrics for the trained model on each prediction:
    *   R-Squared
    *   Mean Absolute Error (MAE)
    *   Mean Squared Error (MSE)
*   **Web Interface**: A simple and clean user interface for entering data and viewing results.

## Dataset

The model is trained on the "California Housing" dataset. The application expects a CSV file with at least the following columns for training: `longitude`, `latitude`, `housing_median_age`, `total_rooms`, `total_bedrooms`, and `median_house_value`.



## How It Works

1.  The user navigates to the prediction page.
2.  They enter values for the required housing features.
3.  Upon submission, the Django backend loads the dataset.
4.  The data is split into training and testing sets.
5.  A `RandomForestRegressor` model is trained on the data.
6.  The model's performance is evaluated using the test set, and the metrics (R², MAE, MSE) are calculated.
7.  The model predicts the price based on the user's input.
8.  The predicted price and the evaluation metrics are displayed to the user.

## Setup and Running the Project

### Prerequisites

*   Python 3.x
*   Django
*   Pandas
*   Scikit-learn
*   NumPy

### Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repository-url>
    cd <project-directory>
    ```

2.  **Install dependencies:**
    ```bash
    pip install django pandas scikit-learn numpy
    ```

3.  **Place the dataset:**
    Make sure your housing dataset (e.g., `housing.csv`) is in the root directory of the project.

4.  **Run the development server:**
    ```bash
    python manage.py runserver
    ```

5.  Open your web browser and go to `http://127.0.0.1:8000/predict` to use the application.
