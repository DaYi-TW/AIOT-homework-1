import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import pandas as pd

# --- 1. Sidebar Configuration ---
st.sidebar.header("Configuration")
n_points = st.sidebar.slider("Number of data points (n)", 0, 500, 100)
coefficient_a = st.sidebar.slider("Coefficient (a in y = ax + b + noise)", 0.0, 10.0, 3.0, 0.1)
noise_var = st.sidebar.slider("Noise Variance (var)", 0.0, 1000.0, 1.0, 0.1)
n_outliers = st.sidebar.number_input("Number of outliers to display (N)", min_value=1, max_value=20, value=5, step=1)
b = 5 # Intercept, kept constant as per original script

# --- 2. Data Generation ---
np.random.seed(42)
X = 2 * np.random.rand(n_points, 1)
y = coefficient_a * X + b + np.random.randn(n_points, 1) * noise_var

# --- 3. Modeling ---
model = LinearRegression()
model.fit(X, y)
y_pred = model.predict(X)

# --- 4. Outlier Detection ---
residuals = (y - y_pred).flatten()
sorted_indices = np.argsort(np.abs(residuals))[::-1]
top_outliers_indices = sorted_indices[:min(n_outliers, len(sorted_indices))]

top_outliers_df = pd.DataFrame({
    "X": X[top_outliers_indices].flatten(),
    "y (Actual)": y[top_outliers_indices].flatten(),
    "Residual": residuals[top_outliers_indices]
})

# --- 5. Main Panel ---
st.title("Linear Regression Interactive Platform")

# --- 5a. Main Chart ---
fig, ax = plt.subplots()

# Plot all data points in blue
ax.scatter(X, y, color="blue", alpha=0.6, label="Generated Data")

# Highlight top outliers in purple if any exist
if len(top_outliers_indices) > 0:
    ax.scatter(
        X[top_outliers_indices],
        y[top_outliers_indices],
        color="purple",
        label="Top Outliers"
    )

# Plot the regression line in red
ax.plot(X, y_pred, color="red", linewidth=2, label="Linear Regression")

ax.set_title("Generated Data and Linear Regression")
ax.set_xlabel("X")
ax.set_ylabel("y")
ax.legend()
st.pyplot(fig)

# --- 5b. Model Coefficients ---
st.header("Model Coefficients")
col1, col2 = st.columns(2)
col1.metric("Coefficient (Slope a)", f"{model.coef_[0][0]:.4f}")
col2.metric("Intercept (b)", f"{model.intercept_[0]:.4f}")

# --- 5c. Top Outliers Table ---
display_count = len(top_outliers_indices)
st.header(f"Top {display_count} Outliers" if display_count else "Top Outliers")
st.table(top_outliers_df)
