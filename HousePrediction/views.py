from django.shortcuts import render
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

def home(request):
    return render(request, 'home.html')

def predict(request):
    return render(request, 'predict.html')

def result(request):
    data = pd.read_csv("USA_Housing.csv")
    data = data.dropna()

    if 'Address' in data.columns:
        data = data.drop(['Address'], axis=1)

    # Use the numeric features that the form provides (n1..n5)
    features = ['longitude', 'latitude', 'housing_median_age', 'total_rooms', 'total_bedrooms']
    X = data[features]
    # Target is the median house value (numeric). The CSV's last column is
    # `ocean_proximity` (categorical), so explicitly select the correct target.
    Y = data['median_house_value']

    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.30)

    model = RandomForestRegressor()
    model.fit(X_train, Y_train)

    # Calculate accuracy
    Y_pred = model.predict(X_test)
    r2 = r2_score(Y_test, Y_pred)
    mae = mean_absolute_error(Y_test, Y_pred)
    mse = mean_squared_error(Y_test, Y_pred)

    metrics = {
        "r_squared": round(r2, 2),
        "mean_absolute_error": round(mae, 2),
        "mean_squared_error": round(mse, 2)
    }

    var1 = float(request.GET['n1'])
    var2 = float(request.GET['n2'])
    var3 = float(request.GET['n3'])
    var4 = float(request.GET['n4'])
    var5 = float(request.GET['n5'])

    pred = model.predict(np.array([var1, var2, var3, var4, var5]).reshape(1, -1))
    pred = round(pred[0])

    price = "The Predicted Price Is " + str(pred)

    return render(request, 'predict.html', {"result2": price, "metrics": metrics})