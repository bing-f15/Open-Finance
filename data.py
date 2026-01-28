import pandas as pd

# Dashboard Mock Data
DASHBOARD_CHART_DATA = pd.DataFrame({
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul'],
    'Value': [4000, 3000, 2000, 2780, 1890, 2390, 3490]
})

DASHBOARD_STATS = [
    {"title": "Total Spending", "value": "$2,340.50", "trend": "12% vs last month", "trend_up": False},
    {"title": "Total Savings", "value": "$12,850.00", "trend": "5% vs last month", "trend_up": True},
    {"title": "Investments", "value": "$45,200.00", "trend": "8.2% all time", "trend_up": True}
]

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
