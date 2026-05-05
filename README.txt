================================================================================
TRADING GUIDE APP - README
================================================================================

A comprehensive Streamlit-based platform for stock analysis, technical 
indicators, 30-day price forecasting, and CAPM-based investment calculations. 
This web application helps investors make informed trading decisions with 
real-time stock data and advanced financial modeling tools.

================================================================================
FEATURES
================================================================================

- Stock Analysis: View detailed stock information including company sector, 
  employees, market cap, beta, P/E ratio, and more
  
- Interactive Charts: Candlestick and line charts with technical indicators 
  (RSI, MACD, Moving Averages)
  
- Stock Prediction: Forecast closing prices for the next 30 days using ARIMA 
  time series models
  
- CAPM Calculations: Calculate Beta values and Expected Returns using the 
  Capital Asset Pricing Model
  
- Real-time Data: Fetch live stock data from Yahoo Finance
  
- Technical Analysis: RSI (Relative Strength Index), MACD (Moving Average 
  Convergence Divergence), and Moving Averages

================================================================================
TECHNOLOGIES USED
================================================================================

- Streamlit: Web application framework
- Pandas: Data manipulation and analysis
- YFinance: Stock data fetching from Yahoo Finance
- Plotly: Interactive data visualizations
- TA & Pandas-TA: Technical analysis indicators
- Statsmodels: ARIMA time series forecasting
- Scikit-learn: Machine learning preprocessing
- NumPy: Numerical computations

================================================================================
PREREQUISITES
================================================================================

- Python 3.7 or higher
- pip (Python package manager)

================================================================================
INSTALLATION
================================================================================

STEP 1: Clone the Repository
--------------------------------
git clone <repository-url>
cd CAPM\ web\ app

STEP 2: Install Required Dependencies
--------------------------------
Option A - Using requirements.txt (Recommended):
pip install -r requirements.txt

Option B - Install packages individually:
pip install streamlit pandas yfinance plotly ta pandas-ta pandas-datareader 
python-dateutil numpy statsmodels scikit-learn

================================================================================
RUNNING THE PROJECT
================================================================================

Start the Streamlit App:
streamlit run Trading_App.py

The application will start and you can access it in your browser at:
- Local URL: http://localhost:8501
- Network URL: http://192.168.1.36:8501

================================================================================
PROJECT STRUCTURE
================================================================================

CAPM web app/
├── Trading_App.py                 # Main home page
├── app.png                         # App logo/image
├── capm_functions.py              # CAPM calculation functions
├── essential_libraries.txt        # List of required libraries
├── requirements.txt               # Python dependencies
├── README.md                      # Markdown documentation
├── README.txt                     # This file (Text documentation)
├── pages/
│   ├── Stock_Analysis.py          # Stock analysis and charting page
│   ├── Stock_Prediction.py        # Price forecasting page
│   ├── CAPM_Return.py             # CAPM calculations page
│   └── utils/
│       ├── __init__.py
│       ├── plotly_figure.py       # Plotting utility functions
│       └── model_train.py         # Machine learning model for forecasting

================================================================================
HOW TO USE
================================================================================

HOME PAGE (Trading_App.py)
-----------
- Overview of the application
- Navigation guide to all features

STOCK ANALYSIS PAGE
-----------
1. Enter a stock ticker (e.g., AMZN, AAPL, TSLA)
2. Select start and end dates
3. View company information (sector, employees, financial metrics)
4. Choose chart type (Candlestick or Line chart)
5. Select technical indicators (RSI, MACD, Moving Averages)
6. Click period buttons to adjust the time range (5D, 1M, 6M, 1Y, 5Y, MAX)

STOCK PREDICTION PAGE
-----------
1. Enter a stock ticker
2. View the RMSE score of the forecasting model
3. See the predicted closing prices for the next 30 days
4. Analyze the forecast with interactive charts

CAPM RETURN PAGE
-----------
1. Select up to 4 stocks from the dropdown
2. Choose the number of years for historical analysis
3. View normalized prices and daily returns
4. See calculated Beta values for each stock
5. View Expected Returns using the CAPM formula

================================================================================
EXAMPLE WORKFLOW
================================================================================

1. Open the app and go to Stock Analysis
2. Enter ticker "AAPL" with a 1-year date range
3. View Apple's stock information and charts
4. Go to Stock Prediction and enter "AAPL"
5. See forecasted prices for the next 30 days
6. Navigate to CAPM Return and select multiple stocks
7. Analyze their beta values and expected returns

================================================================================
TROUBLESHOOTING
================================================================================

PORT ALREADY IN USE
-----------
If port 8501 is already in use:
streamlit run Trading_App.py --server.port 8502

IMPORT ERRORS
-----------
Ensure all packages are installed:
pip install --upgrade -r requirements.txt

DATA LOADING ISSUES
-----------
- Check your internet connection (app needs to fetch live data from Yahoo Finance)
- Try a different stock ticker
- Verify the stock ticker is valid

================================================================================
API DATA SOURCES
================================================================================

- Stock Data: Yahoo Finance (via yfinance)
- S&P 500 Data: Federal Reserve Economic Data (FRED)

================================================================================
CONTRIBUTING
================================================================================

Contributions are welcome! Please feel free to submit a Pull Request.

================================================================================
LICENSE
================================================================================

This project is open source and available under the MIT License.

================================================================================
SUPPORT
================================================================================

For issues, questions, or suggestions, please open an issue on GitHub.

================================================================================
DISCLAIMER
================================================================================

This application is for educational and informational purposes only. 
It is not financial advice. Always consult with a financial advisor before 
making investment decisions. Past performance does not guarantee future results.

================================================================================
