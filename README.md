
# ✈️ Air Crash Data Analysis Dashboard

A **Streamlit-powered interactive dashboard** for analyzing historical air crash data.  
This project provides insightful visualizations and statistical summaries to answer key research questions related to aircraft incidents, fatalities, survivors, operator types, and geographical patterns.

---

## 📌 Features

- **Interactive Charts & Maps**  
  Explore trends and patterns using interactive Altair, Plotly, and Pandas visualizations.

- **Key Research Questions Answered**
  1. Aircraft manufacturers with the highest number of fatal crashes.
  2. Seasonal patterns in crash frequency (by month/quarter).
  3. Countries/regions with the most crashes (with map visualization).
  4. Percentage of crashes involving military vs. civilian operators.
  5. Trend in total fatalities over time.
  6. Military vs. civilian crash counts.
  7. Countries/regions with the highest number of survivors.
  8. Ground fatalities across different countries/regions.
  9. Correlation between passengers aboard and total fatalities.
  10. Fatalities in tropical vs. non-tropical climate zones.

- **Data Cleaning & Preprocessing**  
  Missing values handled, operator type classification, and climate zone grouping.

---

## 🛠️ Technologies Used

- **Python 3.x**
- **Streamlit** – for building the dashboard.
- **Altair** – for interactive charts.
- **Plotly** – for geospatial visualizations.
- **Pandas** – for data manipulation.
- **NumPy** – for numeric computations.

---

## 📂 Project Structure

├── data/ # Dataset(s)
├── pythonproject.ipynb # Jupyter notebook (EDA & analysis code)
├── app.py # Streamlit application script
├── requirements.txt # Python dependencies
└── README.md # Project documentation


---

## 🚀 Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/DeraKc5252/air-crash-dashboard.git
   cd air-crash-dashboard
2. **Create & activate virtual environment (recommended)**
   python -m venv venv
  source venv/bin/activate   # On Mac/Linux
  venv\Scripts\activate      # On Windows
3. **Install dependencies**
  pip install -r requirements.txt
4. **Run the Streamlit app**
   streamlit run app.py
   
---
📈 Insights
* Certain manufacturers dominate historical fatal crash counts.

* Seasonal patterns reveal higher crash frequencies in specific months.

* Military operations account for a significant proportion of crashes in certain regions.

* Tropical zones have distinct fatality trends compared to non-tropical zones.

  ---
🤝 Contributing
Contributions are welcome!
Feel free to fork the repository and submit a pull request with improvements or new features.

---
👤 Author
Emmanuel Patience Chidera
📧 patiencechidera1995@gmail.com
🌐 https://github.com/DeraKc5252

