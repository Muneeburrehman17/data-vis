import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np
from sklearn.linear_model import LinearRegression
import warnings
warnings.filterwarnings('ignore')

# Page config
st.set_page_config(
    page_title="AI Finance Dashboard",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    .sidebar-content {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'expenses' not in st.session_state:
    st.session_state.expenses = pd.DataFrame({
        'Date': pd.date_range(start='2024-01-01', periods=50, freq='D'),
        'Category': np.random.choice(['Food', 'Transport', 'Entertainment', 'Shopping', 'Bills'], 50),
        'Amount': np.random.randint(50, 500, 50),
        'Description': [f'Expense {i+1}' for i in range(50)]
    })

if 'investments' not in st.session_state:
    st.session_state.investments = pd.DataFrame({
        'Asset': ['Stocks', 'Bonds', 'Crypto', 'Real Estate', 'Gold'],
        'Amount': [15000, 8000, 3000, 25000, 5000],
        'Returns': [12.5, 6.2, -8.3, 15.7, 8.9]
    })

# Main header
st.markdown('<h1 class="main-header">🚀 AI-Powered Finance Dashboard</h1>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### 📊 Dashboard Controls")
    
    page = st.selectbox("Select Page", 
                       ["📈 Overview", "💸 Expense Tracker", "📊 Investment Portfolio", 
                        "🎯 Budget Planner", "🤖 AI Insights"])
    
    st.markdown("### 📅 Date Range")
    date_range = st.date_input("Select Period", 
                              value=[datetime.now() - timedelta(days=30), datetime.now()],
                              key="date_range")

# Overview Page
if page == "📈 Overview":
    col1, col2, col3, col4 = st.columns(4)
    
    total_expenses = st.session_state.expenses['Amount'].sum()
    total_investments = st.session_state.investments['Amount'].sum()
    avg_daily_expense = st.session_state.expenses['Amount'].mean()
    financial_score = min(100, max(0, 100 - (total_expenses / total_investments * 50)))
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <h3>💸 Total Expenses</h3>
            <h2>${total_expenses:,.0f}</h2>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <h3>📊 Investments</h3>
            <h2>${total_investments:,.0f}</h2>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <h3>📅 Daily Average</h3>
            <h2>${avg_daily_expense:.0f}</h2>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="metric-card">
            <h3>🎯 Health Score</h3>
            <h2>{financial_score:.0f}/100</h2>
        </div>
        """, unsafe_allow_html=True)
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Expense Trends")
        daily_expenses = st.session_state.expenses.groupby('Date')['Amount'].sum().reset_index()
        fig = px.line(daily_expenses, x='Date', y='Amount', 
                     title="Daily Expense Trend",
                     color_discrete_sequence=['#667eea'])
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("🥧 Expense Categories")
        category_expenses = st.session_state.expenses.groupby('Category')['Amount'].sum()
        fig = px.pie(values=category_expenses.values, names=category_expenses.index,
                    title="Expense Distribution",
                    color_discrete_sequence=px.colors.qualitative.Set3)
        st.plotly_chart(fig, use_container_width=True)

# Expense Tracker Page
elif page == "💸 Expense Tracker":
    st.subheader("💸 Add New Expense")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        new_date = st.date_input("Date", datetime.now())
    with col2:
        new_category = st.selectbox("Category", 
                                   ['Food', 'Transport', 'Entertainment', 'Shopping', 'Bills', 'Other'])
    with col3:
        new_amount = st.number_input("Amount ($)", min_value=0.01, value=50.0)
    
    new_description = st.text_input("Description")
    
    if st.button("➕ Add Expense", type="primary"):
        new_expense = pd.DataFrame({
            'Date': [new_date],
            'Category': [new_category],
            'Amount': [new_amount],
            'Description': [new_description]
        })
        st.session_state.expenses = pd.concat([st.session_state.expenses, new_expense], ignore_index=True)
        st.success("✅ Expense added successfully!")
        st.rerun()
    
    st.subheader("📋 Recent Expenses")
    st.dataframe(st.session_state.expenses.tail(10), use_container_width=True)

# Investment Portfolio Page
elif page == "📊 Investment Portfolio":
    st.subheader("📊 Investment Portfolio Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("💼 Portfolio Allocation")
        fig = px.treemap(st.session_state.investments, 
                        values='Amount', names='Asset',
                        title="Investment Allocation",
                        color='Returns',
                        color_continuous_scale='RdYlGn')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📈 Returns Analysis")
        fig = go.Figure(data=[
            go.Bar(x=st.session_state.investments['Asset'], 
                  y=st.session_state.investments['Returns'],
                  marker_color=['red' if x < 0 else 'green' for x in st.session_state.investments['Returns']])
        ])
        fig.update_layout(title="Asset Returns (%)", xaxis_title="Assets", yaxis_title="Returns (%)")
        st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("💰 Add Investment")
    col1, col2, col3 = st.columns(3)
    with col1:
        asset_name = st.text_input("Asset Name")
    with col2:
        investment_amount = st.number_input("Amount ($)", min_value=0.01, value=1000.0)
    with col3:
        expected_return = st.number_input("Expected Return (%)", value=8.0)
    
    if st.button("📊 Add Investment", type="primary"):
        new_investment = pd.DataFrame({
            'Asset': [asset_name],
            'Amount': [investment_amount],
            'Returns': [expected_return]
        })
        st.session_state.investments = pd.concat([st.session_state.investments, new_investment], ignore_index=True)
        st.success("✅ Investment added successfully!")
        st.rerun()

# Budget Planner Page
elif page == "🎯 Budget Planner":
    st.subheader("🎯 Smart Budget Planner")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Monthly Budget Setup")
        monthly_income = st.number_input("Monthly Income ($)", value=5000.0)
        
        budget_categories = {
            'Food': st.slider("Food Budget (%)", 0, 50, 25),
            'Transport': st.slider("Transport Budget (%)", 0, 30, 15),
            'Entertainment': st.slider("Entertainment Budget (%)", 0, 20, 10),
            'Shopping': st.slider("Shopping Budget (%)", 0, 25, 15),
            'Bills': st.slider("Bills Budget (%)", 0, 40, 20),
            'Savings': st.slider("Savings (%)", 0, 50, 15)
        }
        
        total_budget = sum(budget_categories.values())
        if total_budget != 100:
            st.warning(f"⚠️ Budget total: {total_budget}% (should be 100%)")
    
    with col2:
        st.subheader("📈 Budget vs Actual")
        
        # Calculate actual spending
        current_month_expenses = st.session_state.expenses[
            st.session_state.expenses['Date'].dt.month == datetime.now().month
        ]
        actual_spending = current_month_expenses.groupby('Category')['Amount'].sum()
        
        budget_data = []
        for category, percentage in budget_categories.items():
            if category != 'Savings':
                budget_amount = (monthly_income * percentage) / 100
                actual_amount = actual_spending.get(category, 0)
                budget_data.append({
                    'Category': category,
                    'Budget': budget_amount,
                    'Actual': actual_amount,
                    'Difference': budget_amount - actual_amount
                })
        
        budget_df = pd.DataFrame(budget_data)
        
        fig = go.Figure()
        fig.add_trace(go.Bar(name='Budget', x=budget_df['Category'], y=budget_df['Budget'], marker_color='lightblue'))
        fig.add_trace(go.Bar(name='Actual', x=budget_df['Category'], y=budget_df['Actual'], marker_color='orange'))
        fig.update_layout(title="Budget vs Actual Spending", barmode='group')
        st.plotly_chart(fig, use_container_width=True)

# AI Insights Page
elif page == "🤖 AI Insights":
    st.subheader("🤖 AI-Powered Financial Insights")
    
    # Expense Prediction
    st.subheader("📈 Expense Prediction")
    
    # Prepare data for prediction
    daily_expenses = st.session_state.expenses.groupby('Date')['Amount'].sum().reset_index()
    daily_expenses['Days'] = (daily_expenses['Date'] - daily_expenses['Date'].min()).dt.days
    
    if len(daily_expenses) > 5:
        X = daily_expenses[['Days']]
        y = daily_expenses['Amount']
        
        model = LinearRegression()
        model.fit(X, y)
        
        # Predict next 30 days
        future_days = np.arange(daily_expenses['Days'].max() + 1, daily_expenses['Days'].max() + 31)
        future_predictions = model.predict(future_days.reshape(-1, 1))
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("🔮 Predicted Monthly Expense", f"${future_predictions.sum():,.0f}")
            st.metric("📊 Average Daily Prediction", f"${future_predictions.mean():.0f}")
        
        with col2:
            # Create prediction chart
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=daily_expenses['Date'], y=daily_expenses['Amount'], 
                                   mode='lines+markers', name='Actual', line=dict(color='blue')))
            
            future_dates = pd.date_range(start=daily_expenses['Date'].max() + timedelta(days=1), periods=30)
            fig.add_trace(go.Scatter(x=future_dates, y=future_predictions, 
                                   mode='lines+markers', name='Predicted', line=dict(color='red', dash='dash')))
            
            fig.update_layout(title="Expense Prediction", xaxis_title="Date", yaxis_title="Amount ($)")
            st.plotly_chart(fig, use_container_width=True)
    
    # Financial Recommendations
    st.subheader("💡 Smart Recommendations")
    
    total_expenses = st.session_state.expenses['Amount'].sum()
    total_investments = st.session_state.investments['Amount'].sum()
    
    recommendations = []
    
    if total_expenses > total_investments * 0.1:
        recommendations.append("🔴 High spending detected! Consider reducing discretionary expenses.")
    
    top_category = st.session_state.expenses.groupby('Category')['Amount'].sum().idxmax()
    recommendations.append(f"💡 Your highest expense category is {top_category}. Look for optimization opportunities.")
    
    if st.session_state.investments['Returns'].mean() < 8:
        recommendations.append("📈 Consider diversifying your portfolio for better returns.")
    
    recommendations.append("💰 Set up automatic savings to build your emergency fund.")
    
    for i, rec in enumerate(recommendations, 1):
        st.write(f"{i}. {rec}")
    
    # Savings Goal Calculator
    st.subheader("🎯 Savings Goal Calculator")
    col1, col2 = st.columns(2)
    
    with col1:
        savings_goal = st.number_input("Savings Goal ($)", value=10000.0)
        monthly_savings = st.number_input("Monthly Savings ($)", value=500.0)
    
    with col2:
        if monthly_savings > 0:
            months_needed = savings_goal / monthly_savings
            st.metric("⏰ Months to Goal", f"{months_needed:.1f}")
            st.metric("📅 Target Date", (datetime.now() + timedelta(days=months_needed*30)).strftime("%B %Y"))

# Footer
st.markdown("---")
st.markdown("### 🚀 Built with Streamlit | AI-Powered Finance Dashboard")