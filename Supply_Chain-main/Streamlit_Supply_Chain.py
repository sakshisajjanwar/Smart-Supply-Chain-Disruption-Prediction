import streamlit as st
import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
from streamlit_option_menu  import option_menu
import seaborn as sns
import sqlite3
import joblib

model = joblib.load("best_model.pkl")
scaler = joblib.load("scaler.pkl")

##load data
df = pd.read_excel("New_data_SC.xlsx")
try:
    df = pd.read_excel("New_data_SC.xlsx")
    st.success("Dataset Loaded")
except Exception as e:
    st.error(e)

## page theme
st.set_page_config(page_title="Smart Supply Chain Platform",
    page_icon="🚚",layout="wide")

st.title("📦 Supply Chain Intelligence System")
st.write("Frontend Loaded Successfully")

## siebar Edits   
st.sidebar.info(f"Total Rows: {df.shape[0]} | Total Columns: {df.shape[1]}")
st.sidebar.markdown(
    "---"
)
st.sidebar.title("Smart Supply Chain")
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Module",
    [   "Home", "Dashboard Overview","Shipment Explorer","Disruption Prediction",
     "Analytics & Insights","Route Recommendation System","Feedback"]
)

st.sidebar.markdown("---")
with st.sidebar:

    st.markdown("""
    <div style="
        background: linear-gradient(90deg, #2563eb, #06b6d4);
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 20px;
    ">
        <h2 style="color:white; margin:0;">
            🚚 Smart Supply Intelligence System
        </h2>
        <p style="color:white; margin:0;">
            AI-Powered Dashboard
        </p>
    </div>
    """, unsafe_allow_html=True)

##1. HOME PAGE
if page=="Home":
        st.markdown("""
### Welcome!

This dashboard helps monitor supply chain operations,
predict shipment disruptions, analyze supplier performance,
and optimize transportation decisions.
""")
        st.dataframe(df.head(5))

        col1,col2,col3,col4,col5 = st.columns(5)
        with col1:
            st.info("📊 Dashboard Overview")
        with col2:
            st.info("🚚 Shipment Tracking")
        with col3:
            st.success("🤖 Disruption Prediction")
        with col4:
            st.warning("📊 Analytics ")
        with col5:
            st.warning("💬Feedback")

        st.subheader("🔄 System Workflow")

        st.markdown("""
        Supplier ➜ Shipment ➜ Transport ➜ Analytics ➜ Recommendation ➜ Making Decision
        """)
        st.subheader("📂 Dataset Summary")
        st.markdown("""
        The dataset contains information about:
        - Shipments
        - Suppliers
        - Warehouses
        - Transport Modes
        - Route Distance
        - Weather Conditions
        - Traffic Levels
        - Transportation Cost
        - Delay Hours
        - Disruption Status
        """)

##2. DASHBOARD OVERVIEW PAGE 
elif page== "Dashboard Overview":
    st.title("📊 Dashboard Overview")
    st.subheader("📌 Key Performance Indicators")

    st.markdown("""
    This dashboard provides a real-time overview of supply chain operations.
    Monitor shipment activity, transportation costs, delivery delays, and supplier performance
    to identify operational bottlenecks and improve logistics efficiency.
    """)

##Display: Total Shipments ,Total Delays ,Total Transportation Cost ,Average Delay Hours 
    col1,col2,col3,col4 = st.columns(4)
    col1.metric("📦  Total Shipments", len(df))
    col2.metric(
        "⚠ Total Delays",
        (df["Delay_Hours"] > 0).sum()
        )
    col3.metric(
        "💰 Total Cost",
        f"₹ {df['Delivery_Cost'].sum():,.0f}"
    )
    col4.metric(
        "⏳ Avg Delay Hours",
        f"{df['Delay_Hours'].mean():.2f} hrs"
    )

    total_shipments = len(df)
    total_delays = (df["Delay_Hours"] > 0).sum()
    total_cost = df["Delivery_Cost"].sum()
    avg_delay = df["Delay_Hours"].mean()
    st.subheader("📈 Shipment Trend")
    st.caption(
        "Shows shipment volume over time to identify demand patterns and operational trends."
    )

    df["Shipment_Date"] = pd.to_datetime(df["Shipment_Date"])
    shipment_trend = (
        df.groupby("Shipment_Date")
        .size()
        .reset_index(name="Total_Shipments")
    )

    ## Bar Charts Visualization of Shipment Trends

    fig, ax = plt.subplots(figsize=(10,5))
    ax.bar(
        shipment_trend["Shipment_Date"],
        shipment_trend["Total_Shipments"],
        color="purple"
    )

    ax.set_title("Shipment Trend")
    ax.set_xlabel("Shipment Date")
    ax.set_ylabel("Number of Shipments")
    plt.xticks(rotation=45)

    st.pyplot(fig)

    ## Line Chart visualization for Delay trends

    st.subheader("⏳ Delay Trend Analysis")
    st.markdown("""
    This chart shows how average shipment delays change over time,
    helping identify operational bottlenecks and disruption periods.
    """)

    # Convert to datetime
    df["Shipment_Date"] = pd.to_datetime(df["Shipment_Date"])

    # Average delay by date
    delay_trend = (
        df.groupby("Shipment_Date")["Delay_Hours"]
        .mean()
        .reset_index()
    )

    # Plot
    fig, ax = plt.subplots(figsize=(10,5))

    ax.plot(
        delay_trend["Shipment_Date"],
        delay_trend["Delay_Hours"],
        marker="o"
    )

    ax.set_title("Delay Trend Over Time")
    ax.set_xlabel("Shipment Date")
    ax.set_ylabel("Average Delay Hours")

    plt.xticks(rotation=45)
    st.pyplot(fig)

    ## Bar Graph for Supplier Performance

    st.subheader("🏭 Supplier Performance")
    st.markdown("""
    Monitor supplier reliability by comparing average delay hours and
    delivery performance across all suppliers.
    """)
    st.subheader("🔵 Supplier Rating vs Delay")

    fig, ax = plt.subplots(figsize=(8,5))
    sns.scatterplot(
        data=df,
        x="Supplier_Rating",
        y="Delay_Hours",
        ax=ax
    )
    st.pyplot(fig)

##3. SHIPMENT EXPLORER PAGE
elif page== "Shipment Explorer":
    st.title("Shipment Explorer ")
    st.subheader("🚚 Transport Mode Analysis")

    st.markdown("""
    This chart compares different transportation modes used across shipments.
    It helps evaluate the efficiency, cost, and delay performance of each transport mode,
    allowing organizations to choose the most reliable and cost-effective logistics strategy.
    """)
    st.subheader("🚚 Shipment Explorer")

    # Filters
    col1, col2, col3 = st.columns(3)
    with col1:
        supplier = st.selectbox(
            "Select Supplier",
            ["All"] + sorted(df["Supplier_Name"].unique().tolist())
        )
    with col2:
        warehouse = st.selectbox(
            "Select Warehouse",
            ["All"] + sorted(df["Warehouse_City"].unique().tolist())
        )
    with col3:
        transport = st.selectbox(
            "Select Transport Mode",
            ["All"] + sorted(df["Transport_Mode"].unique().tolist())
        )

    # Apply Filters
    filtered_df = df.copy()

    if supplier != "All":
        filtered_df = filtered_df[
            filtered_df["Supplier_Name"] == supplier
        ]

    if warehouse != "All":
        filtered_df = filtered_df[
            filtered_df["Warehouse_Location"] == warehouse
        ]

    if transport != "All":
        filtered_df = filtered_df[
            filtered_df["Transport_Mode"] == transport
        ]

    # Summary Metrics
    st.subheader("📊 Shipment Summary")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "📦 Total Shipments",
            len(filtered_df)
        )
    with col2:
        st.metric(
            "⚠️ Total Delays",
            (filtered_df["Delay_Hours"] > 0).sum()
        )
    with col3:
        st.metric(
            "💰 Total delivery Cost",
            f"₹ {filtered_df['Delivery_Cost'].sum():,.0f}"
        )

    # Display Shipment Details
    st.subheader("📋 Shipment Details")

    display_columns = [
        "Shipment_ID",
        "Supplier_Name",
        "Warehouse_City",
        "Transport_Mode",
        "Delay_Hours",
        "Delivery_Cost"
    ]

    st.dataframe(
        filtered_df[display_columns],
        use_container_width=True
    )

    ## Shipment Details

    st.subheader("📦 Shipment Status Overview")
    status_count = df["Disruption_Status"].value_counts()

    fig, ax = plt.subplots(figsize=(8,5))
    ax.bar(
        status_count.index.astype(str),
        status_count
    )

    ax.set_title("Shipment Status Distribution")
    ax.set_xlabel("Disruption Status")
    ax.set_ylabel("Number of Shipments")
    st.pyplot(fig)

    ## Delay Hours

    st.subheader("⏳ Delay Hours Distribution")
    fig, ax = plt.subplots(figsize=(8,5))

    ax.hist(df["Delay_Hours"], bins=20)
    ax.set_title("Distribution of Delay Hours")
    ax.set_xlabel("Delay Hours")
    ax.set_ylabel("Number of Shipments")

    st.pyplot(fig)

    ## Transportational Cost

    st.subheader("💰 Transportational Cost Analysis")
    fig, ax = plt.subplots(figsize=(8,5))

    ax.boxplot(df["Delivery_Cost"])
    ax.set_title("Delivery Cost Distribution")
    ax.set_ylabel("Cost")

    st.pyplot(fig)

    ## 3 Disruption Prediction 
    import pickle
    model = pickle.load(open("master_supply_chain_model.pkl", "rb"))

##4.DISRUPTION PREDICTION PAGE
elif page == "Disruption Prediction":

    st.title("🤖 Disruption Prediction")
    st.subheader("Predict Expected Delay Hours")
    # ==========================
    # User Inputs
    # ==========================
    supplier_rating = st.slider(
        "⭐ Supplier Rating",
        min_value=1.0,
        max_value=5.0,
        value=3.0
    )

    route_distance = st.number_input(
        "🛣 Route Distance (KM)",
        min_value=0.0,
        value=100.0
    )

    transport_mode = st.selectbox(
        "🚚 Transport Mode",
        ["Truck", "Rail", "Ship"]
    )

    weather_condition = st.selectbox(
        "🌦 Weather Condition",
        ["Clear", "Rain", "Snow", "Storm"]
    )

    traffic_level = st.selectbox(
        "🚦 Traffic Level",
        ["Low", "Moderate", "Severe"]
    )
    # ==========================
    # Prediction
    # ==========================
    if st.button("🔮 Predict Delay"):

        # Same encoding used in ML model

        transport_map = {
            "Rail": 0,
            "Ship": 1,
            "Truck": 2
        }

        weather_map = {
            "Clear": 0,
            "Rain": 1,
            "Snow": 2,
            "Storm": 3
        }

        traffic_map = {
            "Low": 0,
            "Moderate": 1,
            "Severe": 2
        }

    # Create input dataframe
        input_df = pd.DataFrame({
            "Supplier_Rating": [supplier_rating],
            "Weather_Condition": [weather_map[weather_condition]],
            "Traffic_Level": [traffic_map[traffic_level]],
            "Transport_Mode": [transport_map[transport_mode]],
            "Route_Distance": [route_distance]
        })

    # Prediction
        predicted_delay = model.predict(input_df)[0]

        # ==========================
        # Result
        # ==========================
        st.subheader("📊 Prediction Result")

        st.metric(
            "⏳ Predicted Delay Hours",
            f"{predicted_delay:.2f}"
        )

        # ==========================
        # Risk Level
        # ==========================
        if predicted_delay < 5:
            risk = "🟢 Low Risk"
        elif predicted_delay < 15:
            risk = "🟡 Medium Risk"
        else:
            risk = "🔴 High Risk"
        st.success(f"Risk Level: {risk}")

        if predicted_delay < 5:
            action = "Proceed with current shipment plan."

        elif predicted_delay < 15:
            action = "Consider alternate transport route."

        else:
            action = "Select alternative supplier or expedite shipment."

        st.info(f"💡 Suggested Action: {action}")
        st.progress(min(int(predicted_delay * 5), 100))

##5. INSIGHTS AND ANALYSIS
elif page == "Analytics & Insights":

    st.title("📊 Analytics & Insights")
    col1, col2, col3 = st.columns(3)
    with col1:
        selected_supplier = st.selectbox(
            "🏭 Supplier",
            ["All"] + sorted(df["Supplier_Name"].unique().tolist())
        )
    with col2:
        selected_transport = st.selectbox(
            "🚚 Transport Mode",
            ["All"] + sorted(df["Transport_Mode"].unique().tolist())
        )
    with col3:
        date_range = st.date_input(
            "📅 Date Range",
            value=(
                df["Shipment_Date"].min(),
                df["Shipment_Date"].max()
            )
        )
    filtered_df = df.copy()

    if selected_supplier != "All":
        filtered_df = filtered_df[
            filtered_df["Supplier_Name"] == selected_supplier
        ]
    if selected_transport != "All":
        filtered_df = filtered_df[
            filtered_df["Transport_Mode"] == selected_transport
        ]
    if len(date_range) == 2:
        start_date, end_date = date_range
        filtered_df = filtered_df[
            (filtered_df["Shipment_Date"] >= pd.to_datetime(start_date))
            &
            (filtered_df["Shipment_Date"] <= pd.to_datetime(end_date))
        ]

    ## 1 Supplier analysis

    st.subheader("🏭 Supplier Analysis")

    supplier_analysis = (
        filtered_df.groupby("Supplier_Name")["Delay_Hours"]
        .mean()
        .sort_values()
    )

    fig, ax = plt.subplots(figsize=(10,5))
    supplier_analysis.plot(
        kind="bar",
        ax=ax
    )
    ax.set_ylabel("Average Delay Hours")
    st.pyplot(fig)

    ## 2 Route analysis

    st.subheader("🛣 Route Analysis")

    route_analysis = (
        filtered_df.groupby("Route_Distance")["Delivery_Cost"]
        .mean()
    )
    fig, ax = plt.subplots(figsize=(10,5))
    ax.scatter(
        filtered_df["Route_Distance"],
        filtered_df["Delivery_Cost"]
    )

    ax.set_xlabel("Route Distance")
    ax.set_ylabel("Delivery Cost")
    st.pyplot(fig)

    ## 3 . Transport anlaysis

    st.subheader("🚚 Transport Mode Analysis")
    transport_analysis = filtered_df["Transport_Mode"].value_counts()
    st.bar_chart(transport_analysis)

##6. RECOMMENDATION SYSTEM 
elif page == "Route Recommendation System":
    st.title("🛣 Route Recommendation System")
    source = st.text_input("📍 Source Location")
    destination = st.text_input("🎯 Destination Location")
    if st.button("🔍 Find Best Route"):

        if source and destination:
            route_name = f"{source} ➜ {destination}"
            lowest_risk = 2.5
            estimated_time = 8.0

            st.success("Best Route Found")
            st.metric("🛣 Best Route", route_name)
            st.metric("⚠ Lowest Delay Risk", lowest_risk)
            st.metric("🚚 Estimated Delivery Time", estimated_time)

        else:
            st.warning("Please enter Source and Destination")

##7. FEEDBACK 
elif page== "Feedback":
    satisfaction = st.selectbox(
    "😊 Satisfaction Level",
    [
        "Very Satisfied",
        "Satisfied",
        "Neutral",
        "Unsatisfied",
        "Very Unsatisfied"
    ]
    )
    recommend = st.radio(
    "Would you recommend this system?",
    ["Yes", "No"]
    )
    if st.button("🚀 Submit Feedback"):
        st.success(
        "Thank you for your valuable feedback!"
        )
        st.balloons()