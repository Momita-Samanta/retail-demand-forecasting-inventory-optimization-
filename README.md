# 🛒 Retail Produce Sales Forecasting & Inventory Optimization

A machine learning pipeline that forecasts daily produce sales and generates data-driven inventory recommendations using Random Forest and XGBoost regressors — built on real-world retail transaction data.

---

## 📌 Project Overview

This project analyzes historical sales data from a retail store to:
- Predict future **unit sales** for produce items
- Generate **recommended inventory levels** accounting for demand variability
- Identify patterns such as **weekend effects** and **promotional impact**

The pipeline covers the full ML lifecycle: data extraction → feature engineering → model training → evaluation → visualization.

---

## 🗂️ Dataset

- **Source:** Favorita Mart SQLite database (`favorita_mart.db`)
- **Scope:** Store #1 | Product Family: `PRODUCE` | Date range: After `2017-01-01`
- **Key tables used:** `train`, `items`
- **Target variable:** `unit_sales` (negative values clipped to 0 to remove returns)

---

## ⚙️ Feature Engineering

The following features were engineered from raw transaction data:

| Feature | Description |
|---|---|
| `sales_lag_1` to `sales_lag_7` | Sales from the past 1–7 days (per item) |
| `rolling_mean_7` | 7-day rolling average of unit sales |
| `rolling_std_7` | 7-day rolling standard deviation (demand volatility) |
| `day_of_week` | Day of week (0 = Monday, 6 = Sunday) |
| `is_weekend` | Binary flag: 1 if Saturday or Sunday |
| `onpromotion` | Binary flag: whether item was on promotion |

---

## 🧠 Models

### 1. Random Forest Regressor
```
n_estimators = 100  
max_depth    = 10  
random_state = 42
```

### 2. XGBoost Regressor
```
n_estimators  = 300  
learning_rate = 0.05  
max_depth     = 8  
subsample     = 0.8  
colsample_bytree = 0.8
```

Both models are trained on a **log-transformed target** (`log1p(unit_sales)`) and predictions are inverse-transformed (`expm1`) before evaluation.

---

## 📊 Evaluation Metrics

| Metric | Description |
|---|---|
| **RMSE** | Root Mean Squared Error (in original unit scale) |
| **SMAPE** | Symmetric Mean Absolute Percentage Error — handles zero-sales days gracefully |

> A small epsilon (`1e-8`) is added to the SMAPE denominator to prevent division by zero.

---

## 📦 Inventory Recommendation Logic

Recommended inventory is computed as:

```
recommended_inventory = predicted_sales + 0.5 × rolling_std_7
```

This adds a **safety stock buffer** proportional to recent demand volatility, reducing the risk of stockouts during high-variance periods.

---

## 📈 Visualizations

- **Actual vs. Predicted Sales** — line plot comparing model output to ground truth for a sample item
- **Inventory Recommendation Overlay** — dashed line showing the suggested order quantity
- **Weekend Markers** — vertical bands highlighting Saturday/Sunday patterns

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| `sqlite3` / `SQLAlchemy` | Database connection and querying |
| `pandas` | Data manipulation and feature engineering |
| `numpy` | Numerical operations and log transforms |
| `scikit-learn` | Random Forest model and RMSE metric |
| `xgboost` | Gradient boosting model |
| `matplotlib` | Sales and inventory visualizations |
| `ipython-sql` | Inline SQL in Jupyter notebooks |

---

## 🚀 Getting Started

### 1. Install Dependencies

```bash
pip install ipython-sql pandas sqlalchemy scikit-learn xgboost matplotlib prettytable==3.9.0
```

### 2. Set Up the Database

Ensure `favorita_mart.db` is in your working directory. Then run the SQL setup cell to create the `reliance_produce_analysis` table:

```sql
CREATE TABLE IF NOT EXISTS reliance_produce_analysis AS
SELECT t.date, t.item_nbr, t.unit_sales, t.onpromotion, i.family,
       CAST(strftime('%w', t.date) AS INTEGER) AS day_of_week
FROM train t
JOIN items i ON t.item_nbr = i.item_nbr
WHERE i.family = 'PRODUCE' AND t.store_nbr = 1 AND t.date > '2017-01-01';
```

### 3. Run the Notebook

Open the project notebook and run all cells top to bottom. The pipeline will:
1. Load and clean the data
2. Engineer lag and rolling features
3. Train both models on 80% of the data
4. Evaluate on the held-out 20%
5. Generate inventory recommendations and charts

---

## 📁 Project Structure

```
📦 retail-sales-forecasting/
├── favorita_mart.db          # SQLite database with raw transaction data
├── sales_forecasting.ipynb   # Main Jupyter notebook (full pipeline)
└── README.md                 # Project documentation
```

---

## 🔮 Future Improvements

- [ ] Add store-level generalization (currently scoped to Store #1)
- [ ] Incorporate external features: holidays, weather, local events
- [ ] Hyperparameter tuning with cross-validation
- [ ] Deploy as a real-time forecasting API
- [ ] Extend to all product families beyond PRODUCE

---

## 👤 Momita Samanta

Built as a retail analytics and demand forecasting project to demonstrate end-to-end ML pipeline development on real-world transactional data.
