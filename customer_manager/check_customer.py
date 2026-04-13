# GUI에서 등록은 했는데 목록이 안 보일 때 DB 자체는 정상인지 확인

import sqlite3
from config import DB_PATH

print("체크 스크립트 DB 경로:", DB_PATH)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# 핵심
cursor.execute("""
SELECT customer_id, name, phone, gender, first_visit_date
FROM customers
ORDER BY customer_id DESC
""")

rows = cursor.fetchall()

print("저장된 고객 수:", len(rows))
for row in rows:
    print(row)

conn.close()