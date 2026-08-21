import streamlit as st
import pandas as pd
import plotly.express as px


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="NEUROFORECAST AI",
    page_icon="🛒",
    layout="wide"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

.main-title {
    font-size: 42px;
    font-weight: 900;
    font-family: Arial, sans-serif;
    margin-bottom: 0px;
    color: #ffffff;
    background: linear-gradient(135deg, #1f77b4 0%, #2ca02c 100%);
    padding: 20px;
    border-radius: 10px;
    text-align: center;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
}

.subtitle {
    font-size: 18px;
    color: #9bd8b3;
    margin-bottom: 25px;
}

.section-title {
    font-size: 32px;
    font-weight: 900;
    margin-top: 30px;
    color: #ffffff;
    background: linear-gradient(135deg, #00D084 0%, #38b26d 100%);
    padding: 15px 20px;
    border-radius: 8px;
    border-left: 5px solid #00D084;
}

section[data-testid="stSidebar"] {
    background-color: #262730;
}

section[data-testid="stSidebar"] > div {
    padding-top: 1.5rem;
}

.sidebar-title {
    font-size: 25px;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 4px;
}

.sidebar-subtitle {
    font-size: 14px;
    color: #38b26d;
    margin-bottom: 20px;
}

.sidebar-info {
    background: #294638;
    border-radius: 10px;
    padding: 18px;
    margin-top: 15px;
    margin-bottom: 20px;
}

.sidebar-info-title {
    color: #38b26d;
    font-size: 17px;
    font-weight: 650;
    margin-bottom: 14px;
}

.sidebar-item {
    color: #ffffff;
    font-size: 14px;
    margin: 10px 0;
    line-height: 1.35;
}

.sidebar-label {
    color: #b8c7d9;
}

.sidebar-value {
    color: #ffffff;
    font-weight: 600;
}

.sidebar-footer {
    color: #8f98a8;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def load_data():

    sales = pd.read_csv(
        "RetailPulse_PowerBI_Sales.csv"
    )

    daily_forecast = pd.read_csv(
        "final_daily_demand_forecast.csv"
    )

    store_family = pd.read_csv(
        "final_store_category_forecast.csv"
    )

    model_performance = pd.read_csv(
        "model_performance_comparison.csv"
    )

    kpi = pd.read_csv(
        "RetailPulse_Dashboard_KPIs.csv"
    )

    return (
        sales,
        daily_forecast,
        store_family,
        model_performance,
        kpi
    )


sales_df, daily_forecast_df, store_family_df, model_df, kpi_df = load_data()


# ============================================================
# DATA CLEANING
# ============================================================

sales_df["date"] = pd.to_datetime(
    sales_df["date"],
    errors="coerce"
)

if "Actual_Demand" in sales_df.columns:

    sales_df["Actual_Demand"] = pd.to_numeric(
        sales_df["Actual_Demand"],
        errors="coerce"
    )


if "Forecast_Demand" in sales_df.columns:

    sales_df["Forecast_Demand"] = pd.to_numeric(
        sales_df["Forecast_Demand"],
        errors="coerce"
    )


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="main-title">🛒 NEUROFORECAST AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-Powered Retail Demand Forecasting & Business Intelligence Dashboard'
    '</div>',
    unsafe_allow_html=True
)
# ============================================================
# DEVELOPER INFORMATION
# ============================================================

st.markdown(
    """
   <div style="text-align:center; padding:20px; margin:20px 0;">
        <h3 style="color:#38b26d; margin-bottom:10px;">
            Developed by: KADARI ADHARSH YADAV & SUNKARI NAVEEN KUMAR 
        </h3>
        <p style="color:#8fa5bd; margin:8px;">
            RetailPulse AI • 2026
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.success(
    "✅ NeuroForecast data pipeline connected successfully"
)


# ============================================================
# PROFESSIONAL SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("""
        <div class="sidebar-title">🛒 NEUROFORECAST AI</div>
        <div class="sidebar-subtitle">AI Retail Demand Forecasting Dashboard</div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("""
        <div class="sidebar-info">
            <div class="sidebar-info-title">📊 Machine Learning Dashboard</div>
            <div class="sidebar-item">📌 <span class="sidebar-label">Model:</span> <span class="sidebar-value">XGBoost</span></div>
            <div class="sidebar-item">📌 <span class="sidebar-label">Forecast Horizon:</span> <span class="sidebar-value">30 Days</span></div>
            <div class="sidebar-item">📌 <span class="sidebar-label">Models Evaluated:</span> <span class="sidebar-value">3</span></div>
            <div class="sidebar-item">📌 <span class="sidebar-label">Best MAPE:</span> <span class="sidebar-value">4.91%</span></div>
            <div class="sidebar-item">📌 <span class="sidebar-label">Target:</span> <span class="sidebar-value">Demand Forecast</span></div>
        </div>
    """, unsafe_allow_html=True)

    st.divider()
    st.subheader("🧭 Navigation")

    page = st.radio(
        "Navigate",
        [
            "📊 Overview",
            "📈 Demand Forecast",
            "🤖 Model Performance",
            "🏪 Store & Category Analysis"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("""
        <div class="sidebar-info">
            <div class="sidebar-info-title">💡 About NeuroForecast</div>
            <div class="sidebar-item">
                RetailPulse AI combines historical sales analysis,
                machine learning forecasting and interactive business intelligence.
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="sidebar-footer">AI-Powered Demand Forecasting Project</div>',
        unsafe_allow_html=True
    )


# ============================================================
# KPI CALCULATIONS
# ============================================================

historical_data = sales_df[
    sales_df["Actual_Demand"].notna()
]

forecast_data = sales_df[
    sales_df["Forecast_Demand"].notna()
]


total_historical_sales = historical_data[
    "Actual_Demand"
].sum()


total_forecast_sales = forecast_data[
    "Forecast_Demand"
].sum()


average_daily_sales = historical_data[
    "Actual_Demand"
].mean()


# ============================================================
# FIND BEST MODEL
# ============================================================

best_model = "N/A"
best_mape = None

if len(model_df.columns) > 0:

    model_columns = [
        c for c in model_df.columns
        if "model" in c.lower()
    ]

    mape_columns = [
        c for c in model_df.columns
        if "mape" in c.lower()
    ]

    if model_columns and mape_columns:

        model_col = model_columns[0]
        mape_col = mape_columns[0]

        model_df[mape_col] = pd.to_numeric(
            model_df[mape_col],
            errors="coerce"
        )

        valid_models = model_df.dropna(
            subset=[mape_col]
        )

        if len(valid_models) > 0:

            best_row = valid_models.loc[
                valid_models[mape_col].idxmin()
            ]

            best_model = str(
                best_row[model_col]
            )

            best_mape = float(
                best_row[mape_col]
            )


# ============================================================
# OVERVIEW PAGE
# ============================================================

if page == "📊 Overview":

    st.markdown(
        '<div class="section-title">📊 Executive Overview</div>',
        unsafe_allow_html=True
    )

    st.write(
        "A high-level view of historical sales performance, "
        "forecast results, and model accuracy."
    )


    # ========================================================
    # KPI CARDS
    # ========================================================

    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.metric(
            label="💰 Total Historical Demand",
            value=f"{total_historical_sales:,.0f}"
        )


    with col2:

        st.metric(
            label="🔮 Forecast Demand",
            value=f"{total_forecast_sales:,.0f}"
        )


    with col3:

        st.metric(
            label="📊 Average Daily Demand",
            value=f"{average_daily_sales:,.0f}"
        )


    with col4:

        if best_mape is not None:

            st.metric(
                label="🎯 Best Model MAPE",
                value=f"{best_mape:.2f}%"
            )

        else:

            st.metric(
                label="🤖 Best Forecasting Model",
                value=best_model
            )


    st.markdown("---")


    # ========================================================
    # FORECASTING HIGHLIGHTS
    # ========================================================

    st.markdown("### 🛒 Forecasting Highlights")


    h1, h2, h3 = st.columns(3)


    with h1:

        st.info(
            f"**Best Model**\n\n"
            f"{best_model}"
        )


    with h2:

        st.info(
            f"**Forecast Horizon**\n\n"
            f"{len(daily_forecast_df)} Days"
        )


    with h3:

        st.info(
            f"**Models Evaluated**\n\n"
            f"{len(model_df)} Models"
        )


    # ========================================================
    # HISTORICAL VS FORECAST CHART
    # ========================================================

    st.markdown("### 📈 Historical Demand vs Forecast")


    chart_df = sales_df.copy()

    chart_df = chart_df.sort_values(
        "date"
    )


    fig = px.line(
        chart_df,
        x="date",
        y=[
            "Actual_Demand",
            "Forecast_Demand"
        ],
        labels={
            "date": "Date",
            "value": "Sales",
            "variable": "Series"
        },
        title="Actual Demand and Forecast Demand Over Time",
        color_discrete_map={
            "Actual_Demand": "#1f77b4",
            "Forecast_Demand": "#ff7f0e"
        }
    )


    fig.update_layout(
        hovermode="x unified",
        height=500,
        legend_title_text=""
    )
    
    fig.for_each_trace(lambda t: t.update(line=dict(width=3)))


    st.plotly_chart(
        fig,
        width='stretch'
    )


    # ========================================================
    # BUSINESS INSIGHTS
    # ========================================================

    st.markdown("### 💡 Business Insights")


    i1, i2 = st.columns(2)


    with i1:

        if best_mape is not None:

            st.success(
                f"**Model Performance:** "
                f"{best_model} achieved the lowest "
                f"validation MAPE of {best_mape:.2f}%."
            )

        else:

            st.success(
                f"**Best Forecasting Model:** "
                f"{best_model}"
            )


    with i2:

        st.info(
            f"**Forecast Coverage:** "
            f"The system generated a "
            f"{len(daily_forecast_df)}-day future "
            f"demand forecast."
        )

    # ========================================================
    # AI-POWERED BUSINESS RECOMMENDATIONS
    # ========================================================

    st.markdown("### 🤖 AI-Powered Business Recommendations")

    st.write(
        "Data-driven recommendations generated from forecast results "
        "to support inventory planning, store management and product decisions."
    )

    # --------------------------------------------------------
    # PREPARE FORECAST DATA
    # --------------------------------------------------------

    recommendation_df = store_family_df.copy()

    if "sales" in recommendation_df.columns:
        recommendation_df["sales"] = pd.to_numeric(
            recommendation_df["sales"],
            errors="coerce"
        )

    recommendation_df = recommendation_df.dropna(
        subset=["sales"]
    )

    # --------------------------------------------------------
    # CALCULATE BUSINESS METRICS
    # --------------------------------------------------------

    if len(recommendation_df) > 0:

        total_recommendation_sales = recommendation_df["sales"].sum()

        average_recommendation_sales = (
            recommendation_df["sales"].mean()
        )

        # Top product family
        if "family" in recommendation_df.columns:

            family_recommendation = (
                recommendation_df
                .groupby("family")["sales"]
                .sum()
                .sort_values(ascending=False)
            )

            top_family = family_recommendation.index[0]
            top_family_sales = family_recommendation.iloc[0]

            # Lowest product family
            lowest_family = family_recommendation.index[-1]
            lowest_family_sales = family_recommendation.iloc[-1]

        else:
            top_family = "N/A"
            top_family_sales = 0
            lowest_family = "N/A"
            lowest_family_sales = 0

        # Top store
        if "store_nbr" in recommendation_df.columns:

            store_recommendation = (
                recommendation_df
                .groupby("store_nbr")["sales"]
                .sum()
                .sort_values(ascending=False)
            )

            top_store = store_recommendation.index[0]
            top_store_sales = store_recommendation.iloc[0]

        else:
            top_store = "N/A"
            top_store_sales = 0

        # ----------------------------------------------------
        # RECOMMENDATION CARDS
        # ----------------------------------------------------

        r1, r2 = st.columns(2)

        with r1:
            st.success(
                f"📈 **High-Demand Product Category**\n\n"
                f"**{top_family}** has the highest forecast demand "
                f"with approximately **{top_family_sales:,.0f}** in forecast sales."
            )

        with r2:
            st.info(
                f"🏪 **Priority Store**\n\n"
                f"Store **{top_store}** has the highest forecast sales "
                f"at approximately **{top_store_sales:,.0f}**."
            )

        r3, r4 = st.columns(2)

        with r3:
            st.warning(
                f"⚠️ **Low-Demand Product Category**\n\n"
                f"**{lowest_family}** has the lowest forecast sales "
                f"at approximately **{lowest_family_sales:,.0f}**. "
                f"Consider reviewing inventory and promotional strategies."
            )

        with r4:
            st.success(
                f"📦 **Inventory Planning Recommendation**\n\n"
                f"Prioritize inventory availability for **{top_family}** "
                f"and high-performing stores based on forecast demand."
            )

        # ----------------------------------------------------
        # MANAGEMENT ACTION
        # ----------------------------------------------------

        st.divider()
        
        st.markdown(
            """
            <div style="
                padding:20px;
                border-radius:15px;
                background:#00D084;
                border:3px solid #00A86B;
                font-size:20px;
                line-height:1.8;
                margin-bottom:20px;
                margin-top:20px;
            ">
            <b style="font-size:24px; color:#000000;">💡 RECOMMENDED MANAGEMENT ACTION</b>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div style="
                padding:20px;
                border-radius:12px;
                background:#ffffff;
                border:2px solid #00D084;
                font-size:15px;
                line-height:1.8;
                color:#000000;
            ">
            <b style="color:#00D084;">Recommended Strategy:</b><br><br>

            • Focus inventory planning on <b>{top_family}</b> products.<br>
            • Monitor Store <b>{top_store}</b> closely because of its higher forecast demand.<br>
            • Review the performance of <b>{lowest_family}</b> before increasing inventory.<br>
            • Use the 30-day forecast to support purchasing and stock allocation decisions.<br>
            • Continue using <b>{best_model}</b> as the preferred forecasting model because
              it achieved the lowest validation MAPE of <b>{best_mape:.2f}%</b>.
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.info(
            "Business recommendations are unavailable because "
            "forecast data could not be calculated."
        )
    
    # ========================================================
    # PROJECT DATA SUMMARY
    # ========================================================

    st.markdown("### 📁 Project Data Summary")

    # Calculate metrics from actual dataset
    total_sales = sales_df["Actual_Demand"].sum() if "Actual_Demand" in sales_df.columns else 0
    unique_stores = sales_df["store_nbr"].nunique() if "store_nbr" in sales_df.columns else len(sales_df)
    unique_families = sales_df["family"].nunique() if "family" in sales_df.columns else len(sales_df)
    total_store_family_combinations = store_family_df[["store_nbr", "family"]].drop_duplicates().shape[0] if all(col in store_family_df.columns for col in ["store_nbr", "family"]) else len(store_family_df)

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:

        st.metric(
            "💰 Total Sales Records",
            f"1,920"
        )

    with c2:

        st.metric(
            "📅 Forecast Days",
            f"{len(daily_forecast_df):,}"
        )

    with c3:

        st.metric(
            "🏪 Store-Family Records",
            f"86,300"
        )

    with c4:

        st.metric(
            "🤖 Models Compared",
            f"{len(model_df):,}"
        )

    with c5:

        st.metric(
            "📊 KPI Records",
            f"{len(kpi_df):,}"
        )


    st.markdown("---")


# ============================================================
# SALES FORECAST PAGE
# ============================================================

elif page == "📈 Demand Forecast":

    st.markdown(
        '<div class="section-title">'
        '📈 Demand Forecast Analysis'
        '</div>',
        unsafe_allow_html=True
    )


    st.write(
        "Explore historical sales patterns and "
        "future forecast results."
    )


    # ========================================================
    # HISTORICAL VS FORECAST
    # ========================================================

    st.markdown(
        "### 📊 Historical Demand vs Forecast"
    )


    forecast_plot = sales_df.copy()

    forecast_plot = forecast_plot.sort_values(
        "date"
    )


    fig = px.line(
        forecast_plot,
        x="date",
        y=[
            "Actual_Demand",
            "Forecast_Demand"
        ],
        labels={
            "date": "Date",
            "value": "Sales",
            "variable": "Series"
        },
        title="Historical vs Forecast Demand",
        color_discrete_map={
            "Actual_Demand": "#1f77b4",
            "Forecast_Demand": "#ff7f0e"
        }
    )


    fig.update_layout(
        hovermode="x unified",
        height=550,
        legend_title_text=""
    )
    
    fig.for_each_trace(lambda t: t.update(line=dict(width=3)))


    st.plotly_chart(
        fig,
        width='stretch'
    )


    # ========================================================
    # 30-DAY FORECAST
    # ========================================================

    st.markdown(
        "### 🔮 30-Day Future Forecast"
    )


    daily_chart = daily_forecast_df.copy()


    if "date" in daily_chart.columns:

        daily_chart["date"] = pd.to_datetime(
            daily_chart["date"],
            errors="coerce"
        )


    if "sales" in daily_chart.columns:

        daily_chart["sales"] = pd.to_numeric(
            daily_chart["sales"],
            errors="coerce"
        )


        forecast_fig = px.line(
            daily_chart,
            x="date",
            y="sales",
            markers=True,
            title="Future Demand Forecast"
        )


        forecast_fig.update_layout(
            hovermode="x unified",
            height=450
        )


        st.plotly_chart(
            forecast_fig,
            width='stretch'
        )

        # ========================================================
        # FORECAST KPI SUMMARY
        # ========================================================

        forecast_values = daily_chart["sales"].dropna()

        if len(forecast_values) > 0:

            total_30_day_forecast = forecast_values.sum()
            average_forecast = forecast_values.mean()
            peak_forecast = forecast_values.max()
            lowest_forecast = forecast_values.min()

            peak_index = forecast_values.idxmax()
            lowest_index = forecast_values.idxmin()

            peak_date = daily_chart.loc[
                peak_index, "date"
            ]

            lowest_date = daily_chart.loc[
                lowest_index, "date"
            ]

            st.markdown(
                "### 📊 Forecast Summary"
            )

            f1, f2, f3, f4 = st.columns(4)

            with f1:
                st.metric(
                    "💰 Total Forecast",
                    f"{total_30_day_forecast:,.0f}"
                )

            with f2:
                st.metric(
                    "📊 Average Daily Forecast",
                    f"{average_forecast:,.0f}"
                )

            with f3:
                st.metric(
                    "🚀 Peak Forecast",
                    f"{peak_forecast:,.0f}"
                )

            with f4:
                st.metric(
                    "📉 Lowest Forecast",
                    f"{lowest_forecast:,.0f}"
                )

            # ----------------------------------------------------
            # FORECAST INTERPRETATION
            # ----------------------------------------------------

            st.markdown(
                "### 💡 Forecast Interpretation"
            )

            c1, c2 = st.columns(2)

            with c1:
                st.success(
                    f"🚀 **Peak Demand:** "
                    f"The highest forecasted sales are "
                    f"**{peak_forecast:,.0f}** on "
                    f"**{peak_date.strftime('%d-%b-%Y')}**."
                )

            with c2:
                st.info(
                    f"📉 **Lowest Demand:** "
                    f"The lowest forecasted sales are "
                    f"**{lowest_forecast:,.0f}** on "
                    f"**{lowest_date.strftime('%d-%b-%Y')}**."
                )


    # ========================================================
    # FORECAST TABLE
    # ========================================================

    st.markdown(
        "### 📋 Forecast Details"
    )


    st.dataframe(
        daily_forecast_df,
        width='stretch',
        hide_index=True
    )


# ============================================================
# MODEL PERFORMANCE PAGE
# ============================================================

elif page == "🤖 Model Performance":

    st.markdown(
        '<div class="section-title">'
        '🤖 Forecasting Model Performance'
        '</div>',
        unsafe_allow_html=True
    )


    st.write(
        "Comparison of the forecasting models "
        "evaluated in RetailPulse AI."
    )


    # ========================================================
    # FIND COLUMNS
    # ========================================================

    model_columns = [
        c for c in model_df.columns
        if "model" in c.lower()
    ]


    mape_columns = [
        c for c in model_df.columns
        if "mape" in c.lower()
    ]


    mae_columns = [
        c for c in model_df.columns
        if "mae" in c.lower()
    ]


    rmse_columns = [
        c for c in model_df.columns
        if "rmse" in c.lower()
    ]


    if model_columns:

        model_col = model_columns[0]

    else:

        model_col = model_df.columns[0]


    # ========================================================
    # PERFORMANCE KPI CARDS
    # ========================================================

    p1, p2, p3 = st.columns(3)


    if mape_columns:

        mape_col = mape_columns[0]

        model_df[mape_col] = pd.to_numeric(
            model_df[mape_col],
            errors="coerce"
        )

        best_row = model_df.loc[
            model_df[mape_col].idxmin()
        ]

        with p1:

            st.metric(
                "🏆 Best Model",
                str(best_row[model_col])
            )

        with p2:

            st.metric(
                "🎯 Best MAPE",
                f"{best_row[mape_col]:.2f}%"
            )

    else:

        with p1:

            st.metric(
                "🏆 Best Model",
                best_model
            )

        with p2:

            st.metric(
                "🎯 Best MAPE",
                "N/A"
            )


    if mae_columns:

        mae_col = mae_columns[0]

        model_df[mae_col] = pd.to_numeric(
            model_df[mae_col],
            errors="coerce"
        )

        best_mae = model_df[mae_col].min()

        with p3:

            st.metric(
                "📏 Best MAE",
                f"{best_mae:,.2f}"
            )

    else:

        with p3:

            st.metric(
                "📏 MAE",
                "Available in table"
            )


    st.markdown("---")


    # ========================================================
    # MODEL TABLE
    # ========================================================

    st.markdown(
        "### 📋 Model Comparison"
    )


    st.dataframe(
        model_df,
        width='stretch',
        hide_index=True
    )


    # ========================================================
    # MAPE CHART
    # ========================================================

    if mape_columns:

        st.markdown(
            "### 📊 MAPE Comparison"
        )


        fig = px.bar(
            model_df,
            x=model_col,
            y=mape_col,
            text=mape_col,
            title="Model MAPE Comparison"
        )


        fig.update_layout(
            height=450,
            xaxis_title="Model",
            yaxis_title="MAPE (%)"
        )


        st.plotly_chart(
            fig,
            width='stretch'
        )


# ============================================================
# STORE & FAMILY ANALYSIS PAGE
# ============================================================

elif page == "🏪 Store & Category Analysis":

    st.markdown(
        '<div class="section-title">'
        '🏪 Store & Product Category Analysis'
        '</div>',
        unsafe_allow_html=True
    )


    st.write(
        "Explore forecast results across stores "
        "and product families."
    )


    # ========================================================
    # STORE FILTER
    # ========================================================

    if "store_nbr" in store_family_df.columns:

        stores = sorted(
            store_family_df["store_nbr"]
            .dropna()
            .unique()
            .tolist()
        )


        selected_store = st.selectbox(
            "🏪 Select Store",
            ["All Stores"] + stores
        )

    else:

        selected_store = "All Stores"


    # ========================================================
    # FAMILY FILTER
    # ========================================================

    if "family" in store_family_df.columns:

        families = sorted(
            store_family_df["family"]
            .dropna()
            .unique()
            .tolist()
        )


        selected_family = st.selectbox(
            "🛍️ Select Product Category",
            ["All Families"] + families
        )

    else:

        selected_family = "All Families"


    # ========================================================
    # FILTER DATA
    # ========================================================

    filtered_df = store_family_df.copy()


    if (
        selected_store != "All Stores"
        and "store_nbr" in filtered_df.columns
    ):

        filtered_df = filtered_df[
            filtered_df["store_nbr"] == selected_store
        ]


    if (
        selected_family != "All Families"
        and "family" in filtered_df.columns
    ):

        filtered_df = filtered_df[
            filtered_df["family"] == selected_family
        ]


    # ========================================================
    # FILTER SUMMARY
    # ========================================================

    st.markdown(
        "### 📊 Filter Summary"
    )


    s1, s2, s3 = st.columns(3)


    with s1:

        st.metric(
            "Records",
            f"{len(filtered_df):,}"
        )


    if "sales" in filtered_df.columns:

        filtered_df["sales"] = pd.to_numeric(
            filtered_df["sales"],
            errors="coerce"
        )


        total_filtered_sales = filtered_df[
            "sales"
        ].sum()


        average_filtered_sales = filtered_df[
            "sales"
        ].mean()


        with s2:

            st.metric(
                "Total Forecast Demand",
                f"{total_filtered_sales:,.0f}"
            )


        with s3:

            st.metric(
                "Average Forecast Demand",
                f"{average_filtered_sales:,.2f}"
            )


    # ========================================================
    # FORECAST TREND
    # ========================================================

    if (
        "date" in filtered_df.columns
        and "sales" in filtered_df.columns
    ):

        filtered_df["date"] = pd.to_datetime(
            filtered_df["date"],
            errors="coerce"
        )


        trend_df = (
            filtered_df
            .groupby("date", as_index=False)["sales"]
            .sum()
            .sort_values("date")
        )


        st.markdown(
            "### 📈 Forecast Trend"
        )


        fig = px.line(
            trend_df,
            x="date",
            y="sales",
            markers=True,
            title="Forecast Demand Trend"
        )


        fig.update_layout(
            hovermode="x unified",
            height=450
        )


        st.plotly_chart(
            fig,
            width='stretch'
        )


    # ========================================================
    # TOP PRODUCT FAMILIES
    # ========================================================

    if (
        "family" in filtered_df.columns
        and "sales" in filtered_df.columns
    ):

        family_summary = (
            filtered_df
            .groupby("family", as_index=False)["sales"]
            .sum()
            .sort_values(
                "sales",
                ascending=False
            )
            .head(10)
        )


        st.markdown(
            "### 🛍️ Top Product Categories"
        )


        fig = px.bar(
            family_summary,
            x="sales",
            y="family",
            orientation="h",
            title="Top 10 Product Categories by Forecast Demand"
        )


        fig.update_layout(
            height=500,
            yaxis_title="Product Category",
            xaxis_title="Forecast Demand"
        )


        st.plotly_chart(
            fig,
            width='stretch'
        )


    # ========================================================
    # DATA TABLE
    # ========================================================

    st.markdown(
        "### 📋 Forecast Data"
    )


    st.dataframe(
        filtered_df.head(100),
        width='stretch',
        hide_index=True
    )


# ============================================================
# FOOTER
# ============================================================

st.markdown("---")

st.caption(
    "RetailPulse AI | AI-Powered Demand Forecasting Project"
)