"""
Linear Regression with CRISP-DM (scikit-learn)
"""

# 1. Business Understanding
# Goal: Predict target y from feature X using Linear Regression

# 2. Data Understanding
import numpy as np
import matplotlib.pyplot as plt

# Generate synthetic data (y = 3x + 5 + noise)
np.random.seed(42)
X = 2 * np.random.rand(100, 1)
y = 3 * X + 5 + np.random.randn(100, 1)

plt.scatter(X, y, color="blue", alpha=0.6)
plt.title("Generated Data")
plt.xlabel("X")
plt.ylabel("y")
plt.show()

# 3. Data Preparation
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Modeling
from sklearn.linear_model import LinearRegression

model = LinearRegression()
model.fit(X_train, y_train)

print("Coefficient (slope):", model.coef_[0][0])
print("Intercept:", model.intercept_[0])

# 5. Evaluation
from sklearn.metrics import mean_squared_error, r2_score

y_pred = model.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("MSE:", mse)
print("R^2:", r2)

# Plot results
plt.scatter(X_test, y_test, color="blue", label="Actual")
plt.plot(X_test, y_pred, color="red", linewidth=2, label="Predicted")
plt.title("Linear Regression: Actual vs Predicted")
plt.xlabel("X")
plt.ylabel("y")
plt.legend()
plt.show()

# 6. Deployment (Save Model)
import joblib
joblib.dump(model, "linear_regression_model.pkl")
print("Model saved as linear_regression_model.pkl")
