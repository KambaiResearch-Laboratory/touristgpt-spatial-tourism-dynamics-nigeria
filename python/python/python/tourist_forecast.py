# TouristGPT - Tourist Arrival Forecasting (Starter)
# Forecast future arrivals to help managers plan sustainably
# Replace dummy data with real data: NTDC, site records, etc.

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# Example: monthly arrivals - replace with real data
# Add features: month, holiday, season, etc.
data = pd.DataFrame({
    'month': range(1, 37),
    'arrivals': [200, 250, 300, 400, 350, 500, 600, 550, 400, 300, 250, 280] * 3,
    'is_holiday': [0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 1] * 3,
    'is_festival': [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0] * 3,
})

# Lag features
for lag in [1, 2, 3]:
    data[f'lag_{lag}'] = data['arrivals'].shift(lag)

data = data.dropna()
features = ['month', 'is_holiday', 'is_festival', 'lag_1', 'lag_2', 'lag_3']
X = data[features]
y = data['arrivals']

# Train / test: last 6 months as test
X_train, X_test = X[:-6], X[-6:]
y_train, y_test = y[:-6], y[-6:]

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("MAE:", mean_absolute_error(y_test, pred))
print("Actual:", list(y_test.values))
print("Predicted:", pred.round(0))

# Next step: If forecast > capacity, trigger optimization
# to re-route tourists to less crowded sites
