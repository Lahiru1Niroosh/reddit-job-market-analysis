# 📈 Job Market Skill Tracker (Reddit Data Pipeline)

## 🎯 Overview
This project is an end-to-end data pipeline that scrapes real-time discussions from Reddit to identify the most in-demand skills for Data Engineers and Analysts.

## 🏗️ The Architecture (Medallion Layers)
1. **Bronze (Raw):** Scraped raw JSON data from Reddit via Python `requests`.
2. **Silver (Cleaned):** Processed text data using **SQL (DuckDB)** to count specific skill mentions.
3. **Gold (Insight):** Visualized trends using `Seaborn` and performed a growth projection.

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Database/SQL:** DuckDB
- **Data Handling:** Pandas
- **Visualization:** Matplotlib, Seaborn
- **Environment:** Python Venv (Virtual Environment)

## 📊 Results
As of my latest run, **Python** and **SQL** remain the dominant skills required in the industry.
![Skill Chart](data/skill_demand_chart.png)

## 🚀 How to Run
1. Clone the repo.
2. Activate venv: `source .venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `python scraper.py && python analyze_data.py && python visualize_data.py`