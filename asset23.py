# investment_app.py
import streamlit as st
import pandas as pd
import plotly.express as px

# ----------------------------
# 📘 Generate Dataset
# ----------------------------

def create_investment_dataset():
    data = []

    # Low Risk (Age 45–65)
    low_assets = [
        "Government Bonds", "Fixed Deposits", "Treasury Bills", "Corporate Bonds", "Debt Mutual Funds",
        "Savings Account", "Post Office Schemes", "Public Provident Fund (PPF)", "National Savings Certificate (NSC)",
        "Short-term Bond Funds", "Money Market Funds", "Liquid Funds", "Dividend Stocks", "Gold ETF", "Infrastructure Bonds"
    ]
    low_risk = [5, 4, 3, 6, 7, 3, 4, 5, 6, 6, 5, 4, 8, 7, 9]
    low_reward = [7, 6, 5, 8, 8, 5, 6, 7, 8, 8, 7, 6, 9, 8, 9]
    low_time = [3, 2, 1, 3, 4, 1, 2, 5, 5, 3, 2, 1, 4, 3, 5]
    low_alloc = [10, 8, 7, 7, 7, 5, 6, 8, 6, 6, 6, 5, 5, 4, 4]

    # Medium Risk (Age 30–45)
    med_assets = [
        "Balanced Mutual Funds", "Large Cap Equity Funds", "Gold ETF", "Index Funds", "Corporate Bond Funds",
        "REITs", "Hybrid Funds", "Value Stocks", "ETF Portfolios", "Blue Chip Stocks",
        "Target Date Funds", "International ETFs", "Government Infrastructure Bonds", "Multi-Asset Funds", "Real Estate Funds"
    ]
    med_risk = [15, 16, 14, 12, 15, 13, 14, 16, 15, 17, 13, 14, 15, 16, 18]
    med_reward = [13, 14, 12, 11, 13, 12, 11, 15, 13, 14, 12, 13, 11, 14, 15]
    med_time = [6, 8, 5, 7, 6, 8, 7, 9, 8, 7, 7, 9, 8, 9, 10]
    med_alloc = [7, 8, 7, 6, 6, 5, 6, 8, 6, 7, 5, 5, 5, 6, 7]

    # High Risk (Age 20–30)
    high_assets = [
        "Small Cap Stocks", "Cryptocurrency", "Emerging Market Funds", "Private Equity", "Venture Capital",
        "Tech Startups", "Thematic Funds", "Growth ETFs", "Foreign Stocks", "IPO Investments",
        "High-Yield Bonds", "Commodities Futures", "Leveraged ETFs", "AI/Tech Funds", "Blockchain Startups"
    ]
    high_risk = [40, 45, 35, 50, 48, 50, 38, 42, 36, 44, 30, 35, 40, 45, 50]
    high_reward = [25, 28, 22, 30, 27, 30, 24, 25, 23, 28, 21, 22, 25, 26, 29]
    high_time = [15, 12, 14, 18, 20, 15, 13, 14, 15, 16, 12, 13, 17, 14, 20]
    high_alloc = [7, 8, 7, 6, 6, 7, 6, 6, 6, 7, 6, 6, 7, 6, 7]

    # Combine into DataFrame
    for i in range(15):
        data.append(["Low", low_assets[i], low_risk[i], low_reward[i], low_time[i], low_alloc[i]])
        data.append(["Medium", med_assets[i], med_risk[i], med_reward[i], med_time[i], med_alloc[i]])
        data.append(["High", high_assets[i], high_risk[i], high_reward[i], high_time[i], high_alloc[i]])

    df = pd.DataFrame(data, columns=["Risk Profile", "Asset Class", "Risk Level (%)", "Expected Reward (%)", "Time of Investment (Years)", "Allocation (%)"])
    return df

# ----------------------------
# 🌐 Streamlit UI
# ----------------------------

st.set_page_config(page_title="Investment Asset Class Analyzer", layout="wide")

st.title("💹 Investment Asset Class Analyzer")
st.write("Analyze asset classes by **Risk**, **Reward**, and **Investment Horizon** for different risk profiles.")

df = create_investment_dataset()

# Sidebar Filters
risk_filter = st.sidebar.selectbox("Select Risk Profile", ["All", "Low", "Medium", "High"])
if risk_filter != "All":
    df = df[df["Risk Profile"] == risk_filter]

# Display Table
st.subheader("📊 Investment Dataset")
st.dataframe(df, use_container_width=True)

# Visualization 1: Risk vs Reward Scatter
fig1 = px.scatter(df, x="Risk Level (%)", y="Expected Reward (%)",
                  color="Risk Profile", size="Allocation (%)",
                  hover_data=["Asset Class"], title="Risk vs Reward Comparison")
st.plotly_chart(fig1, use_container_width=True)

# Visualization 2: Time of Investment
fig2 = px.bar(df, x="Asset Class", y="Time of Investment (Years)",
              color="Risk Profile", title="Investment Time Horizon", text_auto=True)
st.plotly_chart(fig2, use_container_width=True)

# Visualization 3: Allocation Pie
alloc_df = df.groupby("Risk Profile")["Allocation (%)"].sum().reset_index()
fig3 = px.pie(alloc_df, names="Risk Profile", values="Allocation (%)", title="Total Allocation by Risk Profile")
st.plotly_chart(fig3, use_container_width=True)

# Download Option
csv = df.to_csv(index=False).encode('utf-8')
st.download_button("📥 Download Dataset as CSV", data=csv, file_name="investment_dataset.csv", mime="text/csv")

st.success("✅ Data and visualizations generated successfully!")
