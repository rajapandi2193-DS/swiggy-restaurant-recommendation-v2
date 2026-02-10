
# 🍽️ Swiggy Restaurant Recommendation System

A content-based restaurant recommendation system built using **Python**, **Pandas**, and **Streamlit**.  
The application recommends restaurants based on **cuisine preference** and **minimum rating** using real Swiggy restaurant data.

---

## 🚀 Features
- Cleaned and preprocessed real-world Swiggy dataset
- Handles missing and inconsistent data
- Supports multi-cuisine restaurants
- Interactive Streamlit web application
- Real-time restaurant recommendations

---

## 🛠️ Tech Stack
- Python
- Pandas
- NumPy
- Streamlit

---

## 📂 Project Structure


swiggy_restaurant_recommendation/
│
├── app.py
├── README.md
├── requirements.txt
├── data/
│ ├── raw/
│ │ └── swiggy_data.csv
│ └── processed/
│ └── cleaned_data.csv
├── src/
│ ├── data_cleaning.py
│ └── preprocessing.py
└── venv/


---

## 📊 Dataset
- Source: Swiggy restaurant data
- Total Records: 2,56,000+
- Key Columns:
  - name
  - city
  - cuisine
  - rating
  - rating_count

---

## 🧠 Recommendation Logic
- Text normalization and cleaning
- Multi-label cuisine splitting
- Content-based filtering using:
  - Cuisine keyword
  - Minimum rating
- Results sorted by rating and popularity

---

## ▶️ How to Run the App

```bash
pip install -r requirements.txt
streamlit run app.py

📸 Sample Output

The app displays:

Total available restaurants

Matching restaurants count

Recommended restaurants table

🎓 Use Case

Personalized restaurant discovery

Food recommendation platforms

Data analytics and ML capstone projects

👨‍💻 Author

Rajapandi