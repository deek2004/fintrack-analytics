# FinTrack Analytics Platform

A full-stack fintech transaction analytics system built with PostgreSQL, Flask, and Apache Superset.

## Tech Stack
- **Database**: PostgreSQL 15 — 3-table relational schema (users, merchants, transactions)
- **Backend**: Flask REST API — 4 endpoints serving live fintech KPIs as JSON
- **Dashboard**: Apache Superset — KPI tiles, time-series trends, merchant rankings
- **Data**: 500+ seeded transactions across 12 merchants and 50 users

## API Endpoints
| Endpoint | Description |
|---|---|
| `GET /api/summary` | Total revenue, transaction count, avg ticket size |
| `GET /api/top-merchants` | Merchants ranked by completed revenue |
| `GET /api/monthly-trend` | Month-by-month revenue and volume |
| `GET /api/transactions` | Recent transactions with filters |

## Dashboard KPIs
- Total completed revenue: ₹22,43,784
- Top merchant: Airtel (₹2,49,198)
- 7 months of transaction history
- Real-time filtering by date range

## Run Locally
```bash
# Start PostgreSQL
brew services start postgresql@15

# Start Flask API
cd fintrack
source venv/bin/activate
python app.py

# Start Superset
docker start superset
```

## Project Structurefintrack/
├── app/
│   ├── init.py
│   ├── db.py        # PostgreSQL connection
│   └── routes.py    # API endpoints
├── config.py
├── schema.sql       # Database schema
├── seed.py          # Data seeder
└── app.py
fintrack/
├── app/
│   ├── init.py
│   ├── db.py        # PostgreSQL connection
│   └── routes.py    # API endpoints
├── config.py
├── schema.sql       # Database schema
├── seed.py          # Data seeder
└── app.py

