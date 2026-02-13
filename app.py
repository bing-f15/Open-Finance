import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from styles import apply_custom_styles, card_html
from data import (
    DASHBOARD_CHART_DATA, DASHBOARD_STATS, PORTFOLIOS, 
    MOCK_PORTFOLIO_PERFORMANCE, CATEGORY_DATA, CATEGORY_COLORS, 
    get_spending_forecast
)
from chatbot import get_rulebook_content, init_gemini, get_chat_response

# Page configuration
st.set_page_config(
    page_title="Open Finance Pro",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom styles
apply_custom_styles()

# Initialize session state
if 'gemini_api_key' not in st.session_state:
    st.session_state.gemini_api_key = ""
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'context' not in st.session_state:
    st.session_state.context = get_rulebook_content()

# Sidebar Navigation
with st.sidebar:
    st.markdown("<h1 class='text-gradient'>FinFlow Pro</h1>", unsafe_allow_html=True)
    st.markdown("---")
    page = st.radio("Navigation", ["📊 Dashboard", "💸 Spending", "📈 Investment", "🤖 CBUAE Chat"])
    
    st.markdown("---")
    st.markdown("### Settings")
    api_key = st.text_input("Gemini API Key", value=st.session_state.gemini_api_key, type="password")
    if api_key != st.session_state.gemini_api_key:
        st.session_state.gemini_api_key = api_key
    
    st.markdown("---")
    st.markdown("### Financial Health")
    health_score = 78
    st.progress(health_score / 100)
    st.markdown(f"<div style='text-align: center; color: #10b981; font-weight: 700;'>Score: {health_score}/100</div>", unsafe_allow_html=True)

# --- Dashboard Page ---
if page == "📊 Dashboard":
    st.markdown("<h1 class='text-gradient'>Financial Overview</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8;'>Advanced analytics and financial health monitoring.</p>", unsafe_allow_html=True)

    # Summary Cards
    cols = st.columns(3)
    for i, stat in enumerate(DASHBOARD_STATS):
        with cols[i]:
            st.markdown(card_html(stat['title'], stat['value'], stat['trend'], stat['trend_up']), unsafe_allow_html=True)

    # Charts Row
    col_main, col_side = st.columns([2, 1])

    with col_main:
        st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
        st.subheader("Monthly Cash Flow")
        fig = px.area(
            DASHBOARD_CHART_DATA, 
            x='Month', 
            y='Value',
            color_discrete_sequence=['#3b82f6']
        )
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='#f8fafc',
            xaxis=dict(showgrid=False, linecolor='rgba(255,255,255,0.1)'),
            yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', linecolor='rgba(255,255,255,0.1)'),
            margin=dict(l=0, r=0, t=20, b=0),
            height=350
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_side:
        st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
        st.subheader("Spending by Category")
        fig_pie = px.pie(
            CATEGORY_DATA, 
            values='Amount', 
            names='Category',
            color='Category',
            color_discrete_map=CATEGORY_COLORS,
            hole=0.6
        )
        fig_pie.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='#f8fafc',
            margin=dict(l=0, r=0, t=20, b=0),
            height=350,
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.2,
                xanchor="center",
                x=0.5
            )
        )
        st.plotly_chart(fig_pie, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

# --- Spending Page ---
elif page == "💸 Spending":
    st.markdown("<h1 class='text-gradient'>Spending & Projections</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8;'>Analyze past behavior and forecast future expenses.</p>", unsafe_allow_html=True)

    # Forecasting Section
    st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
    st.subheader("🔮 3-Month Spending Forecast")
    
    # Calculate forecast
    forecast_df = get_spending_forecast(DASHBOARD_CHART_DATA)
    
    # Combine for visualization
    combined_data = pd.concat([
        DASHBOARD_CHART_DATA.assign(Type='Historical'),
        forecast_df.assign(Type='Forecast')
    ])
    
    # Custom plotly trace for forecast
    fig_forecast = go.Figure()
    
    # Last historical point for connection
    last_hist = DASHBOARD_CHART_DATA.iloc[-1]
    
    fig_forecast.add_trace(go.Scatter(
        x=DASHBOARD_CHART_DATA['Month'], 
        y=DASHBOARD_CHART_DATA['Value'],
        name='Historical',
        line=dict(color='#3b82f6', width=4),
        fill='tozeroy',
        fillcolor='rgba(59, 130, 246, 0.1)'
    ))
    
    # Connect last hist to first forecast
    fig_forecast.add_trace(go.Scatter(
        x=[last_hist['Month']] + forecast_df['Month'].tolist(),
        y=[last_hist['Value']] + forecast_df['Value'].tolist(),
        name='Forecast',
        line=dict(color='#10b981', width=4, dash='dash'),
    ))
    
    fig_forecast.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font_color='#f8fafc',
        xaxis=dict(showgrid=False, linecolor='rgba(255,255,255,0.1)'),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', linecolor='rgba(255,255,255,0.1)'),
        margin=dict(l=0, r=0, t=20, b=0),
        height=400,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig_forecast, use_container_width=True)
    
    st.info("The forecast is based on a linear trend analysis of your last 7 months of spending data.")
    st.markdown("</div>", unsafe_allow_html=True)

    # Upload Section
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
        st.markdown("### 📤 Upload Transactions")
        uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)
            st.success("File uploaded successfully!")
            st.dataframe(df.head(), use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='glass-panel' style='height: 100%;'>", unsafe_allow_html=True)
        st.markdown("### 🔑 API Integration")
        st.text_input("CBUAE API Key (Optional)", type="password", help="Enter your CBUAE Open Finance API key")
        st.button("Connect API")
        st.markdown("</div>", unsafe_allow_html=True)

# --- Investment Page ---
elif page == "📈 Investment":
    st.markdown("<h1 class='text-gradient'>Renowned Portfolios</h1>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2.5])
    
    with col1:
        portfolio_names = [p['name'] for p in PORTFOLIOS]
        selected_name = st.radio("Select Strategy", portfolio_names)
        selected_portfolio = next(p for p in PORTFOLIOS if p['name'] == selected_name)
        
        st.markdown(f"""
            <div class='glass-panel' style='margin-top: 20px;'>
                <h3 style='margin: 0;'>{selected_portfolio['name']}</h3>
                <p style='color: #94a3b8; font-size: 0.9rem; margin-top: 10px;'>{selected_portfolio['description']}</p>
                <div style='font-size: 1.5rem; font-weight: 700; color: #10b981; margin-top: 20px;'>
                    {selected_portfolio['returnRate']}% Avg Return
                </div>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        # Performance Chart
        st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
        st.subheader("Historic Returns (Index 100)")
        
        fig = go.Figure()
        for p in PORTFOLIOS:
            is_selected = p['name'] == selected_name
            fig.add_trace(go.Scatter(
                x=MOCK_PORTFOLIO_PERFORMANCE['Year'],
                y=MOCK_PORTFOLIO_PERFORMANCE[p['id']],
                name=p['name'],
                line=dict(
                    color='#3b82f6' if is_selected else 'rgba(148, 163, 184, 0.3)',
                    width=4 if is_selected else 1
                ),
                opacity=1 if is_selected else 0.5
            ))
            
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='#f8fafc',
            xaxis=dict(showgrid=False, linecolor='rgba(255,255,255,0.1)'),
            yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', linecolor='rgba(255,255,255,0.1)'),
            margin=dict(l=0, r=0, t=20, b=0),
            height=350,
            hovermode='x unified',
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

        # Allocation
        st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
        st.subheader("Target Allocation")
        alloc_cols = st.columns(len(selected_portfolio['allocation']))
        for i, alloc in enumerate(selected_portfolio['allocation']):
            with alloc_cols[i]:
                st.markdown(f"""
                    <div style='background: rgba(59, 130, 246, 0.1); border: 1px solid rgba(59, 130, 246, 0.2); border-radius: 8px; padding: 10px; text-align: center; font-size: 0.85rem;'>
                        {alloc}
                    </div>
                """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# --- Chat Page ---
elif page == "🤖 CBUAE Chat":
    st.markdown("<h1 class='text-gradient'>CBUAE Rulebook Assistant</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8;'>Ask questions grounded in the official CBUAE rulebook.</p>", unsafe_allow_html=True)

    if not st.session_state.gemini_api_key:
        st.warning("Please enter your Gemini API Key in the sidebar to use the chatbot.")
    elif not st.session_state.context:
        st.error("Rulebook file not found at `d:\\AI Projects\\Rule book.txt`. Please ensure the file exists.")
    else:
        # Chat interface
        for message in st.session_state.chat_history:
            with st.chat_message(message["role"]):
                st.write(message["content"])

        if prompt := st.chat_input("Ask about CBUAE regulations..."):
            st.session_state.chat_history.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.write(prompt)

            with st.chat_message("assistant"):
                model = init_gemini(st.session_state.gemini_api_key)
                response = get_chat_response(model, st.session_state.context, prompt)
                st.write(response)
                st.session_state.chat_history.append({"role": "assistant", "content": response})
