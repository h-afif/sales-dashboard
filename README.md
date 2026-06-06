# 📊 Sales Dashboard - Interactive Business Analytics

An interactive and modern Sales Analytics Dashboard built with **Python**, **Streamlit**, **Pandas**, and **Plotly**. This application allows users to upload sales data, apply dynamic filters, view key performance indicators (KPIs), and explore interactive visualizations.

Developed as a clean, production-ready data product, this project features a responsive UI, automated date filters, and clean data export capabilities.

---

## 🚀 Features

- **Dynamic KPI Cards:** Real-time calculation of **Total Revenue**, **Total Sales (Quantity)**, and **Best Product**.
- **Interactive Visualizations:**
  - **Revenue by Product:** Bar chart showing performance across different items.
  - **Daily Revenue Trend:** Time-series analysis of sales to observe performance over time.
- **Smart Data Filtering:** Sidebar inputs to filter data by specific products and date ranges.
- **Data Customization & Upload:**
  - Default loading of demo sales data (`data/sales.csv`).
  - File uploader supporting custom CSV files matching the project's schema.
- **Data Export:** Download button to export filtered/cleaned sales data as a new CSV.
- **Responsive Design:** Optimized for wide screen layouts.

---

## 🛠️ Tech Stack

- **Frontend & App Framework:** [Streamlit](https://streamlit.io/) (v1.57+)
- **Data Processing:** [Pandas](https://pandas.pydata.org/) (v2.3+)
- **Environment Management:** [uv](https://github.com/astral-sh/uv) (Fast Python package installer and resolver)

---

## 📁 Project Structure

```text
Dashboard_Project/
├── .gitignore              # Files to ignore in Git version control
├── .python-version         # Python version configuration
├── pyproject.toml          # Project configuration and dependency specifications
├── uv.lock                 # Lockfile for reproducible builds
├── README.md               # Project documentation
├── data/
│   └── sales.csv           # Default demo dataset
└── src/
    └── app.py              # Streamlit application entrypoint
```

---

## 📊 Expected CSV Schema

If you wish to upload your own CSV data, ensure your file contains the following columns:

| Column | Type | Description | Example |
| :--- | :--- | :--- | :--- |
| `date` | YYYY-MM-DD | Date of the transaction | `2024-01-15` |
| `product` | String | Name of the product sold | `Laptop` |
| `price` | Numeric | Unit price of the product | `1200` |
| `quantity` | Integer | Quantity sold | `3` |
| `revenue` | Numeric | Total revenue (`price * quantity`) | `3600` |
| `tax` | Numeric | Applied tax | `720` |

---

## ⚙️ Installation & Setup

This project uses **`uv`** for fast and reliable dependency management.

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/sales-dashboard.git
cd sales-dashboard
```

### 2. Install Dependencies
Make sure you have `uv` installed. If not, install it using:
```bash
# On macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# On Windows (PowerShell)
irm https://astral.sh/uv/install.ps1 | iex
```

Then, install the virtual environment and all project dependencies:
```bash
uv sync
```

---

## 🏃 Running the Application

To run the Streamlit dashboard:

```bash
uv run streamlit run src/app.py
```

Once executed, open your browser and navigate to:
```text
http://localhost:8501
```

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.
