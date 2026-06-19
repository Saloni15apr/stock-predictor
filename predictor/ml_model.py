import numpy as np
from sklearn.linear_model import LinearRegression


def predict_price(history):

    prices = history["Close"].values

    x = np.arange(len(prices)).reshape(-1, 1)

    model = LinearRegression()
    model.fit(x, prices)

    future_day = np.array([[len(prices)]])

    prediction = model.predict(future_day)

    return round(float(prediction[0]), 2)