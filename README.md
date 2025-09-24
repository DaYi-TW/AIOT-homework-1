# Interactive Linear Regression Platform

This project is a web-based interactive platform for visualizing and understanding linear regression. It allows users to dynamically generate data, adjust model parameters, and see the effects on the regression model in real-time.

## Features

*   **Interactive Data Generation:** Control the number of data points, the coefficient (slope), and the noise variance to generate custom datasets.
*   **Real-time Visualization:** Instantly see the generated data, the fitted linear regression line, and identified outliers on a single plot.
*   **Model Parameter Display:** View the calculated coefficient and intercept of the regression model.
*   **Dynamic Outlier Analysis:** Specify the number of top outliers to display in a table, showing their coordinates and residuals.

## Getting Started

Follow these instructions to set up and run the project on your local machine.

### Prerequisites

*   Python 3.7+
*   pip

### Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repository-url>
    cd <repository-directory>
    ```

2.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### Running the Application

To start the Streamlit application, run the following command:

```bash
streamlit run streamlit_app.py
```

This will open the interactive platform in your default web browser.

## File Descriptions

*   `streamlit_app.py`: The main application file containing the Streamlit code for the interactive platform.
*   `app.py`: The original Python script for the linear regression model.
*   `architecture.md`: The architecture design document for the Streamlit application.
*   `requirements.txt`: A list of the Python packages required to run the project.
*   `log.md`: A log of the development steps taken to build and modify the project.
*   `GEMINI.md`: Context file for the Gemini AI assistant.
*   `linear_regression_model.pkl`: A saved version of the trained linear regression model from the original script.
