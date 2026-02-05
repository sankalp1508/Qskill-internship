import pandas as pd
import numpy as np
import pickle
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler

data = pd.read_csv("boston.csv")
print("Dataset Loaded Successfully")

X = data.drop("MEDV", axis=1)
y = data["MEDV"]

X = X.fillna(X.mean())

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("MAE :", mae)
print("RMSE:", rmse)
print("R2 Score:", r2)

pickle.dump(model, open("house_model.pkl", "wb"))
pickle.dump(scaler, open("scaler.pkl", "wb"))

model = pickle.load(open("house_model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

plt.scatter(y_test, y_pred)
plt.xlabel("Actual Price")
plt.ylabel("Predicted Price")
plt.title("Actual vs Predicted")
plt.show()

print("\nEnter House Details:")

values = []
for col in X.columns:
    v = float(input(f"{col}: "))
    values.append(v)

user = np.array(values).reshape(1, -1)
user = scaler.transform(user)
price = model.predict(user)

print("\nPredicted House Price:", price[0], "(in thousands)")

