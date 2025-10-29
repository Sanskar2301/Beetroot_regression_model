#  Beetroot Price Prediction App

This is a Streamlit web application that predicts beetroot prices based on various input features. The application uses a machine learning model trained on historical beetroot price data.


# Prerequisites

Before running this application, make sure you have Python 3.7+ installed on your system.

## Installation


1. Create a virtual environment (recommended):

```bash
python -m venv venv
```

2. Activate the virtual environment:

- On Windows:
```bash
.\venv\Scripts\activate
```

- On macOS/Linux:
```bash
source venv/bin/activate
```


## Dependencies

The following Python packages are required to run the application:

- streamlit
- pandas
- numpy
- scikit-learn (for the pickle module and model)


## Project Structure

```
├── app.py                      # Main Streamlit application file
├── beetroot_Price.csv         # Dataset file
├── beetroot_price_model.pkl   # Trained machine learning model (pickle file)
└── README.md                  # Project documentation
```  
## Running the Application

1. Make sure your virtual environment is activated
2. then run all the steps of notebook one by one
3. save the model then
4. Run the Streamlit app:

```bash
streamlit run app.py
```

5. The application will start and automatically open in your default web browser. If it doesn't, you can access it at `http://localhost:8501`

## Usage

1. The application will display various input fields for different features
2. Select values for categorical features from the dropdown menus
3. Enter values for numerical features in the number input fields
4. Click the "Predict Price" button to get the predicted beetroot price
5. The prediction will be displayed on the screen in Indian Rupees (₹)

