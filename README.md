# 🚚 Smart Supply Chain Disruption Prediction System

An end-to-end **Data Analytics and Machine Learning project** that analyses supply chain operations, identifies shipment delays, evaluates supplier and transportation performance, and predicts potential shipment disruptions.

Built using Python, SQL, Machine Learning, Streamlit and Power BI to transform logistics data into actionable business insights.

---

## 📌 Project Overview

The Smart Supply Chain Disruption Prediction System aims to improve supply chain visibility and operational decision-making through data analytics and predictive modelling.

The project combines:
- Exploratory Data Analysis (EDA)
- Data Cleaning and Feature Engineering
- SQL Database Integration
- Machine Learning-based Shipment Delay Prediction
- Interactive Streamlit Application
- Power BI Business Intelligence Dashboards

The system helps explore shipment performance, understand disruption patterns, analyse transportation costs and estimate expected shipment delays.

---

## 📊 Power BI Dashboards

The project includes five interactive Power BI report pages designed to provide insights into different aspects of supply chain operations.

### 1. Executive Overview
<img width="1372" height="772" alt="Screenshot 2026-07-22 215250" src="https://github.com/user-attachments/assets/5abd5d06-ada2-4dd0-adbf-63c6392c3ac7" />


### 2. Supplier Performance Analysis
![Supplier Dashboard](powerbi/dashboard_images/supplier_dashboard.png)

### 3. Route Analysis
![Route Dashboard](powerbi/dashboard_images/route_dashboard.png)

### 4. Transportation Analysis
![Transportation Dashboard](powerbi/dashboard_images/transportation_dashboard.png)

### 5. Disruption Prediction
![Disruption Prediction Dashboard](powerbi/dashboard_images/disruption_prediction.png)

**Download the complete Power BI report:**

- [Download Interactive Power BI Report (.pbix)](powerbi/Smart_Supply_Chain.pbix)
- [View Power BI Report (PDF)](powerbi/Smart_Supply_Chain.pdf)

*Note: The PBIX file can be opened using Power BI Desktop. The PDF provides a convenient static view of the report.*

---

## ✨ Key Features

- 📊 Interactive Streamlit Dashboard
- 🤖 Machine Learning-based Shipment Delay Prediction
- 📈 Power BI Business Intelligence Dashboards
- 🔍 Shipment Explorer with Filtering Options
- 🚛 Route and Transportation Analysis
- 🏭 Supplier Performance Evaluation
- 🗄️ SQLite Database Integration
- 📉 Data Visualization using Matplotlib
- 📋 Operational KPIs and Business Insights

---

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / Application | Streamlit |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Database | SQLite |
| Data Visualization | Matplotlib, Power BI |
| SQL | SQL |
| Development Tools | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

---

## 📂 Project Structure

```text
Smart-Supply-Chain-Disruption-Prediction/
│
├── data/
│   └── supply_chain_dataset.csv
│
├── powerbi/
│   ├── Smart_Supply_Chain.pbix
│   ├── Smart_Supply_Chain.pdf
│   └── dashboard_images/
│       ├── executive_dashboard.png
│       ├── supplier_dashboard.png
│       ├── route_dashboard.png
│       ├── transportation_dashboard.png
│       └── disruption_prediction.png
│
├── Streamlit_Supply_Chain.py
├── Machine_Learning.ipynb
├── cleaned_project_jupyter.ipynb
├── Logging_Monitoring.ipynb
├── SQL_Integration.sqbpro
├── sql_new.sqbpro
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🤖 Machine Learning Workflow

The project follows an end-to-end Machine Learning workflow:

1. Data Collection
2. Data Cleaning
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. Data Preprocessing
6. Model Training
7. Model Evaluation
8. Shipment Delay Prediction
9. Streamlit Application Integration

---

## 📈 Model Features

The prediction model uses logistics and environmental factors, including:

- Supplier Rating
- Transport Mode
- Weather Condition
- Traffic Level
- Route Distance

### Prediction Output

- Expected Shipment Delay Hours

---

## 🖥️ Streamlit Application Modules

### 🏠 Home
- Project Overview
- Dataset Preview
- KPI Cards
- Workflow Overview

### 📊 Dashboard
- Total Shipments
- Average Delay Hours
- Transportation Cost
- Shipment Trends

### 🔍 Shipment Explorer
- Supplier Filters
- Warehouse Filters
- Transport Mode Filters

### 🤖 Delay Prediction
Users can enter shipment-related information such as supplier rating, route distance, transport mode, weather conditions and traffic level to estimate expected shipment delay hours.

### 📈 Analytics
- Supplier Performance
- Transportation Analysis
- Shipment Delay Trends
- Business Insights

---

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sakshisajjanwar/Smart-Supply-Chain-Disruption-Prediction.git
```

### 2. Navigate to the Project Directory

```bash
cd Smart-Supply-Chain-Disruption-Prediction
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit Application

```bash
streamlit run Streamlit_Supply_Chain.py
```

The application will open in your browser.

---

## 📦 Required Python Libraries

The project uses the following Python libraries:

- Streamlit
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib

SQLite is available through Python's standard library.

---

## 🔮 Future Enhancements

- Real-time Shipment Tracking
- Route Optimization
- Weather API Integration
- Interactive Geographical Maps
- Automated Model Retraining
- Cloud Deployment
- Advanced Predictive Analytics

---

## 👩‍💻 About the Developer

Aspiring Data Analyst | AI & Machine Learning Enthusiast

Interested in building data-driven solutions using Python, SQL, Machine Learning and Business Intelligence tools.

---

## ⭐ Support

If you find this project interesting or useful, consider giving this repository a ⭐ on GitHub!
