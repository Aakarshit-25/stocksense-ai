# ◈ StockSense AI

### Financial Intelligence | Data Science | Machine Learning

**Created by Aakarshit Arora**

StockSense AI is an educational financial analytics and machine learning platform designed to analyse Indian stock market data through interactive visualisation, statistical analysis and artificial intelligence.

## 🌐 Live Application

[Launch StockSense AI](https://stocksense-ai-arora.streamlit.app)

## 🎯 Project Objective

The objective of StockSense AI is to explore the intersection of financial markets, data science and artificial intelligence.

The platform aims to simplify complex financial information, visualise historical market trends and evaluate the effectiveness of machine learning in estimating stock prices.

## 🚀 Key Features

- Historical Indian stock market data
- Interactive financial dashboard
- Line and candlestick charts
- Customisable historical time periods
- 20-day and 50-day moving averages
- Historical return analysis
- Annualised volatility analysis
- Random Forest machine learning model
- Actual versus estimated stock prices
- AI model performance evaluation
- Baseline performance comparison
- Multi-company performance comparison
- Premium dark-themed user interface

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application development |
| Pandas | Data processing and analysis |
| NumPy | Numerical computation |
| Plotly | Interactive data visualisation |
| Scikit-learn | Machine learning |
| yfinance | Historical financial data |
| GitHub | Source code management |
| Streamlit Cloud | Cloud deployment |

## 🧠 Machine Learning Methodology

StockSense AI uses a Random Forest regression model to estimate historical next-day stock prices.

The model is trained on older historical observations and evaluated using later observations.

Mean Absolute Error (MAE) is used to evaluate the model's performance against a simple baseline that assumes the next closing price equals the current closing price.

This approach helps demonstrate the capabilities and limitations of machine learning in financial markets.

The experiment also highlights that artificial intelligence does not necessarily outperform simpler statistical approaches.

## 📊 Application Modules

### 1. Market Overview

Displays historical stock prices, returns, volatility, moving averages and interactive financial charts.

### 2. AI Analysis

Evaluates a Random Forest machine learning model through historical price estimation and performance comparison.

### 3. Company Comparison

Allows users to compare the relative historical performance of multiple Indian companies.

### 4. About

Provides information about the project, its objectives, technologies and limitations.

## 📁 Project Structure

- app.py — Main application
- requirements.txt — Required Python libraries
- .streamlit/config.toml — Interface configuration
- README.md — Project documentation

## 💻 Running Locally

Install the required dependencies:

    pip install -r requirements.txt

Launch the application:

    streamlit run app.py

## 🔮 Future Development

- Financial news sentiment analysis
- Additional machine learning models
- Advanced financial indicators
- Market index comparison
- Expanded company coverage
- Improved model evaluation
- Enhanced dashboard functionality

## ⚠️ Disclaimer

StockSense AI is developed exclusively for educational and research purposes.

Historical market performance does not guarantee future results. Machine learning estimates may contain errors and should not be considered financial or investment advice.

Financial data is sourced through Yahoo Finance using the yfinance library.

## 👨‍💻 Creator

**Created by Aakarshit Arora**

StockSense AI is a student-led project inspired by an interest in financial markets, business, artificial intelligence and data science.

Developed with AI-assisted programming, debugging and documentation.

## 📌 Version

Version 1.0 | December 2026

---

**StockSense AI**

Exploring financial intelligence through data science and artificial intelligence.

© 2026 Aakarshit Arora.
