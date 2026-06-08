-- Users table
CREATE TABLE IF NOT EXISTS users (
    user_id     SERIAL PRIMARY KEY,
    name        VARCHAR(100) NOT NULL,
    email       VARCHAR(255) UNIQUE NOT NULL,
    phone       VARCHAR(20),
    kyc_status  VARCHAR(20) DEFAULT 'verified',
    created_at  TIMESTAMP DEFAULT NOW()
);

-- Merchants table
CREATE TABLE IF NOT EXISTS merchants (
    merchant_id   SERIAL PRIMARY KEY,
    merchant_name VARCHAR(100) NOT NULL,
    category      VARCHAR(50),
    city          VARCHAR(50)
);

-- Transactions table
CREATE TABLE IF NOT EXISTS transactions (
    txn_id       SERIAL PRIMARY KEY,
    user_id      INT REFERENCES users(user_id),
    merchant_id  INT REFERENCES merchants(merchant_id),
    amount       NUMERIC(12,2) NOT NULL,
    currency     CHAR(3) DEFAULT 'INR',
    status       VARCHAR(20) DEFAULT 'completed',
    txn_date     TIMESTAMP DEFAULT NOW()
);
