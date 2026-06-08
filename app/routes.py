from flask import Blueprint, jsonify, request
from app.db import query

bp = Blueprint('api', __name__)

@bp.route('/api/transactions')
def get_transactions():
    limit  = request.args.get('limit', 50)
    status = request.args.get('status', None)
    sql = """
        SELECT t.txn_id, u.name AS user_name, m.merchant_name,
               m.category, t.amount, t.currency,
               t.status, t.txn_date
        FROM   transactions t
        JOIN   users u     ON t.user_id     = u.user_id
        JOIN   merchants m ON t.merchant_id = m.merchant_id
    """
    if status:
        sql += " WHERE t.status = %(status)s"
        sql += " ORDER BY t.txn_date DESC LIMIT %(limit)s"
        rows = query(sql, {"status": status, "limit": int(limit)})
    else:
        sql += " ORDER BY t.txn_date DESC LIMIT %(limit)s"
        rows = query(sql, {"limit": int(limit)})
    return jsonify({"count": len(rows), "transactions": rows})

@bp.route('/api/summary')
def get_summary():
    rows = query("""
        SELECT
            COUNT(*)                                          AS total_transactions,
            SUM(amount)                                       AS total_volume,
            SUM(CASE WHEN status='completed' THEN amount END) AS completed_revenue,
            COUNT(CASE WHEN status='completed' THEN 1 END)   AS completed_count,
            COUNT(CASE WHEN status='failed'   THEN 1 END)    AS failed_count,
            ROUND(AVG(amount)::numeric, 2)                    AS avg_ticket_size
        FROM transactions
    """)
    return jsonify(rows[0])

@bp.route('/api/top-merchants')
def get_top_merchants():
    limit = request.args.get('limit', 10)
    rows  = query("""
        SELECT m.merchant_name, m.category, m.city,
               COUNT(*)                        AS txn_count,
               SUM(t.amount)                   AS total_revenue,
               ROUND(AVG(t.amount)::numeric, 2) AS avg_amount
        FROM   transactions t
        JOIN   merchants m ON t.merchant_id = m.merchant_id
        WHERE  t.status = 'completed'
        GROUP  BY m.merchant_name, m.category, m.city
        ORDER  BY total_revenue DESC
        LIMIT  %(limit)s
    """, {"limit": int(limit)})
    return jsonify({"merchants": rows})

@bp.route('/api/monthly-trend')
def get_monthly_trend():
    rows = query("""
        SELECT
            TO_CHAR(DATE_TRUNC('month', txn_date), 'YYYY-MM') AS month,
            COUNT(*)                                            AS txn_count,
            SUM(amount)                                         AS total_volume,
            SUM(CASE WHEN status='completed' THEN amount END)   AS revenue,
            COUNT(CASE WHEN status='failed'  THEN 1 END)        AS failed_count
        FROM transactions
        GROUP BY 1
        ORDER BY 1
    """)
    return jsonify({"monthly_trend": rows})
