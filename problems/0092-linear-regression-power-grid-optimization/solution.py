import math 
from math import sin, pi 

PI = 3.14159

def power_grid_forecast(consumption_data):
    # 1) Subtract the daily fluctuation (10 * sin(2π * i / 10)) from each data point.
    daily_fluctuation = [10 * sin(2* PI * i / 10) for i in range(1, 11)]
    consumption_data_after_sub = [a - b for a, b in zip(consumption_data, daily_fluctuation)]
    # 2) Perform linear regression on the detrended data.
    days = list(range(1, 11))
    y = consumption_data_after_sub

    mean_x = sum(days) / len(days)
    mean_y = sum(y) / len(y)

    k = sum((x - mean_x) * (yi - mean_y) for x, yi in zip(days, y)) / sum((x - mean_x) ** 2 for x in days)
    b = mean_y - k * mean_x
    # 3) Predict day 15's base consumption.
    predicted_15 = k*15 + b 

    # 4) Add the day 15 fluctuation back.

    real_15 = predicted_15 + 10 * sin(2* PI * 15 / 10)
    # 5) Round, then add a 5% safety margin (rounded up).
    rounded_15 = round(real_15)
    final_forecast = math.ceil(rounded_15 * 1.05)
    # 6) Return the final integer.
    return int(final_forecast)
    pass 