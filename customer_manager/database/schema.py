CREATE_CUSTOMERS_TABLE = '''
CREATE TABLE IF NOT EXISTS customers(
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT NOT NULL UNIQUE,
    gender TEXT,
    first_visit_date TEXT,
    note TEXT,
    caution TEXT,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
'''