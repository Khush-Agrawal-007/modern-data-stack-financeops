CREATE TABLE IF NOT EXISTS raw.raw_online_retail (
    raw_row_id BIGSERIAL PRIMARY KEY,
    invoice_no TEXT,
    stock_code TEXT,
    description TEXT,
    quantity INTEGER,
    invoice_date TIMESTAMP,
    unit_price NUMERIC(12,4),
    customer_id TEXT,
    country TEXT,
    source_file_name TEXT,
    batch_id TEXT,
    ingested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS audit.raw_load_audit (
    load_id BIGSERIAL PRIMARY KEY,
    batch_id TEXT,
    source_file_name TEXT,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    source_row_count INTEGER,
    loaded_row_count INTEGER,
    status TEXT,
    error_message TEXT
);
