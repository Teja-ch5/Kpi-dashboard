# LLM-Powered Multi-Industry KPI Dashboard

An AI-powered business intelligence dashboard that analyzes operational KPIs across multiple industries and generates actionable insights using Groq LLaMA.

## What It Does
- Loads business data from a CSV file
- Sends each entity's KPIs to Groq AI for analysis
- AI generates performance rating, summary, biggest issue, and recommended action
- Builds a clean interactive HTML dashboard viewable in any browser

## Industries Supported
- 🏠 Real Estate (occupancy, revenue, maintenance, vacancies)
- 🛒 E-Commerce (conversion rate, revenue, cart abandonment, returns)
- 🏥 Healthcare (patient satisfaction, revenue, no-show rate, wait time)
- 🏭 Manufacturing (production efficiency, output, defect rate, downtime)
- 🍕 Restaurant (customer rating, revenue, food waste, table turnover)

## Tech Stack
- Python
- Groq API (LLaMA 3.3 70B)
- HTML / CSS (dashboard output)
- CSV (data source — replaceable with SQL database)

## How to Run

1. Clone the repo
```
git clone https://github.com/Teja-ch5/kpi-dashboard.git
```

2. Install dependencies
```
pip install requests python-dotenv
```

3. Create a `.env` file and add your Groq API key
```
GROQ_API_KEY=your-groq-api-key-here
```

4. Run the script
```
python project2.py
```

5. Choose an industry or select all
6. Open `dashboard.html` in your browser

## Sample Dashboard Output

Each card shows:
- Entity name and industry
- All 4 KPI values
- AI performance score (1-10)
- Performance rating (good / average / poor)
- AI-generated summary
- Biggest issue identified
- Recommended action

## Scalability
The pipeline is designed to scale to 500K+ records by replacing the CSV data source with a database connection (PostgreSQL, MySQL, or AWS RDS) without changing any core logic.

## Author
Bhagya Teja Chalicham
MS Computer Science, Georgia State University
