import pandas as pd
import numpy as np

# Dashboard Mock Data (Extended for forecasting)
DASHBOARD_CHART_DATA = pd.DataFrame({
    'Month': ['Aug', 'Sep', 'Oct', 'Nov', 'Dec', 'Jan', 'Feb'],
    'Value': [3800, 3200, 2900, 3500, 4200, 4000, 3400]
})

DASHBOARD_STATS = [
    {"title": "Total Spending", "value": "$3,400.00", "trend": "15% vs last month", "trend_up": False},
    {"title": "Total Savings", "value": "$15,250.00", "trend": "7% vs last month", "trend_up": True},
    {"title": "Investments", "value": "$48,900.00", "trend": "10.5% all time", "trend_up": True}
]

# Spending Categories Data
CATEGORY_DATA = pd.DataFrame({
    'Category': ['Housing', 'Food', 'Transport', 'Utilities', 'Entertainment', 'Healthcare'],
    'Amount': [1500, 600, 400, 300, 400, 200]
})

CATEGORY_COLORS = {
    'Housing': '#3b82f6',
    'Food': '#10b981',
    'Transport': '#f59e0b',
    'Utilities': '#6366f1',
    'Entertainment': '#ec4899',
    'Healthcare': '#ef4444'
}

# Investment Portfolios Data
PORTFOLIOS = [
    {
        'id': 'all-weather',
        'name': 'All Weather Portfolio',
        'description': "Ray Dalio's strategy designed to perform well across all economic environments.",
        'returnRate': '7.2',
        'allocation': ['30% Stocks', '40% Long-Term Bonds', '15% Intermediate Bonds', '7.5% Gold', '7.5% Commodities']
    },
    {
        'id': 'golden-butterfly',
        'name': 'Golden Butterfly',
        'description': 'A stable, high-return portfolio matching the total stock market with gold and bonds.',
        'returnRate': '6.8',
        'allocation': ['20% Total Stock', '20% Small Cap', '20% Long, Bonds', '20% Short Bonds', '20% Gold']
    },
    {
        'id': 'permanent',
        'name': 'Permanent Portfolio',
        'description': "Harry Browne's safety-first portfolio designed to withstand any financial storm.",
        'returnRate': '6.1',
        'allocation': ['25% Stocks', '25% Cash', '25% Gold', '25% Long-Term Bonds']
    },
    {
        'id': '60-40',
        'name': 'Classic 60/40',
        'description': 'The Bogleheads standard. Simple, effective, and time-tested.',
        'returnRate': '8.5',
        'allocation': ['60% Stocks', '40% Bonds']
    },
    {
        'id': 'buffett',
        'name': 'Warren Buffett 90/10',
        'description': 'Betting on American business. High growth potential with higher volatility.',
        'returnRate': '9.8',
        'allocation': ['90% S&P 500', '10% Short-Term Gov Bonds']
    }
]

MOCK_PORTFOLIO_PERFORMANCE = pd.DataFrame({
    'Year': ['2018', '2019', '2020', '2021', '2022', '2023'],
    'all-weather': [100, 114, 122, 130, 118, 126],
    'golden-butterfly': [100, 112, 119, 128, 118, 124],
    'permanent': [100, 108, 115, 120, 118, 123],
    '60-40': [100, 115, 124, 135, 110, 125],
    'buffett': [100, 125, 140, 160, 130, 155]
})

def get_spending_forecast(data, projection_months=3):
    """Simple linear regression to forecast future spending."""
    y = data['Value'].values
    x = np.arange(len(y))
    
    # Linear fit: y = mx + c
    m, c = np.polyfit(x, y, 1)
    
    # Generate future points
    future_x = np.arange(len(y), len(y) + projection_months)
    future_y = m * future_x + c
    
    # Create forecast dataframe
    future_months = ['Mar', 'Apr', 'May'][:projection_months]
    forecast_df = pd.DataFrame({
        'Month': future_months,
        'Value': future_y
    })
    
    return forecast_df
