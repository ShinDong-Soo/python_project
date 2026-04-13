from database.db_manager import DBManager
from models.customer import Customer


class CustomerRepository:
    def __init__(self, db_manager: DBManager):
        self.db_manager = db_manager

    def add_customer(self, customer: Customer) -> None:
        query = """
        INSERT INTO customers (
            name, phone, gender, first_visit_date,
            note, caution, created_at, updated_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """

        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                query,
                (
                    customer.name,
                    customer.phone,
                    customer.gender,
                    customer.first_visit_date,
                    customer.note,
                    customer.caution,
                    customer.created_at,
                    customer.updated_at,
                )
            )
            conn.commit()

    def exists_by_phone(self, phone: str) -> bool:
        query = "SELECT 1 FROM customers WHERE phone = ? LIMIT 1"

        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, (phone,))
            result = cursor.fetchone()
            return result is not None

    def get_all_customers(self) -> list[Customer]:
        query = """
        SELECT
            customer_id, name, phone, gender,
            first_visit_date, note, caution,
            created_at, updated_at
        FROM customers
        ORDER BY customer_id DESC
        """

        with self.db_manager.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query)
            rows = cursor.fetchall()

        print("repository rows:", rows)

        customers = []
        for row in rows:
            customers.append(
                Customer(
                    customer_id=row[0],
                    name=row[1],
                    phone=row[2],
                    gender=row[3] or "",
                    first_visit_date=row[4] or "",
                    note=row[5] or "",
                    caution=row[6] or "",
                    created_at=row[7],
                    updated_at=row[8],
                )
            )

        return customers