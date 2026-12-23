# FinTrack Analytics Platform

A fintech transaction analytics system built with PostgreSQL, Flask and Apache Superset.

![Dashboard](dashboard.png)

## Tech stack

1. Database: PostgreSQL 15 with a three table schema covering users, merchants and transactions.
2. Backend: Flask REST API with four endpoints serving fintech KPIs as JSON.
3. Dashboard: Apache Superset with KPI tiles, time series trends and merchant rankings.
4. Data: over 500 seeded transactions across 12 merchants and 50 users.

## API endpoints

| Endpoint | Description |
|---|---|
| `GET /api/summary` | Total revenue, transaction count and average ticket size |
| `GET /api/top-merchants` | Merchants ranked by completed revenue |
| `GET /api/monthly-trend` | Month by month revenue and volume |
| `GET /api/transactions` | Recent transactions with filters |

## Dashboard KPIs

1. Total completed revenue: ₹22,43,784
2. Top merchant: Airtel at ₹2,49,198
3. Seven months of transaction history
4. Filtering by date range

## Run locally

```bash
brew services start postgresql@15
source venv/bin/activate
python app.py
docker start superset
```

## Project structure

```text
app/
  __init__.py
  db.py
  routes.py
config.py
schema.sql
seed.py
app.py
dashboard.png
```

## Author

Deepak K S, Bengaluru. Computer Science graduate in Artificial Intelligence and Machine Learning, class of 2026.
