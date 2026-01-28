import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from styles import apply_custom_styles, card_html
from data import DASHBOARD_CHART_DATA, DASHBOARD_STATS, PORTFOLIOS, MOCK_PORTFOLIO_PERFORMANCE
from chatbot import get_rulebook_content, init_gemini, get_chat_response

# Page configuration
st.set_page_config(
    page_title="Open Finance App",
    page_icon="💰",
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
    st.markdown("<h1 class='text-gradient'>FinFlow</h1>", unsafe_allow_html=True)
    st.markdown("---")
    page = st.radio("Navigation", ["Dashboard", "Spending", "Investment", "CBUAE Chat"])
    
    st.markdown("---")
    st.markdown("### Settings")
    api_key = st.text_input("Gemini API Key", value=st.session_state.gemini_api_key, type="password")
    if api_key != st.session_state.gemini_api_key:
        st.session_state.gemini_api_key = api_key

# --- Dashboard Page ---
if page == "Dashboard":
    st.markdown("<h1 class='text-gradient'>Financial Overview</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8;'>Welcome back, track your financial health.</p>", unsafe_allow_html=True)

    # Summary Cards
    cols = st.columns(3)
    for i, stat in enumerate(DASHBOARD_STATS):
        with cols[i]:
            st.markdown(card_html(stat['title'], stat['value'], stat['trend'], stat['trend_up']), unsafe_allow_html=True)

    # Main Chart
    st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
    st.subheader("Income vs Spending")
    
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
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# --- Spending Page ---
elif page == "Spending":
    st.markdown("<div style='text-align: center;'>", unsafe_allow_html=True)
    st.markdown("<h1 class='text-gradient' style='font-size: 3rem;'>Spending Data</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8;'>Import your financial data to get started.</p>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
        st.markdown("### 📤 Upload Transactions")
        uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)
            st.success("File uploaded successfully!")
            st.dataframe(df.head(), use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='glass-panel'>", unsafe_allow_html=True)
        st.markdown("### 🔑 API Integration")
        st.text_input("CBUAE API Key (Optional)", type="password", help="Enter your CBUAE Open Finance API key")
        st.button("Connect API")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<p style='text-align: center; color: #64748b; font-size: 0.8rem; margin-top: 50px;'>Your data is processed locally and never sent to external servers unless configured.</p>", unsafe_allow_html=True)

# --- Investment Page ---
elif page == "Investment":
    st.markdown("<h1 class='text-gradient'>Renowned Portfolios</h1>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2.5])
    
    with col1:
        portfolio_names = [p['name'] for p in PORTFOLIOS]
        selected_name = st.radio("Select Strategy", portfolio_names)
        selected_portfolio = next(p for p in PORTFOLIOS if p['name'] == selected_name)
        
        st.markdown(f"""
            <div class='glass-panel' style='margin-top: 20px;'>
                <h3>{selected_portfolio['name']}</h3>
                <p style='color: #94a3b8;'>{selected_portfolio['description']}</p>
                <div style='font-size: 1.5rem; font-weight: 700; color: #10b981;'>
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
            height=400,
            hovermode='x unified'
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
                    <div style='background: rgba(59, 130, 246, 0.1); border: 1px solid rgba(59, 130, 246, 0.2); border-radius: 8px; padding: 10px; text-align: center; font-size: 0.9rem;'>
                        {alloc}
                    </div>
                """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# --- Chat Page ---
elif page == "CBUAE Chat":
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
