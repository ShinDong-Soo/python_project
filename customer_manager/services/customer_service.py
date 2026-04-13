from datetime import datetime

from database.customer_repository import CustomerRepository
from models.customer import Customer
from utils.validators import is_empty, is_valid_date, is_valid_phone


class CustomerService:
    def __init__(self, customer_repository: CustomerRepository):
        self.customer_repository = customer_repository

    def create_customer(
        self,
        name: str,
        phone: str,
        gender: str,
        first_visit_date: str,
        note: str,
        caution: str
    ) -> tuple[bool, str]:
        name = name.strip()
        phone = phone.strip()
        gender = gender.strip()
        first_visit_date = first_visit_date.strip()
        note = note.strip()
        caution = caution.strip()

        if is_empty(name):
            return False, "이름은 필수 입력입니다."

        if is_empty(phone):
            return False, "연락처는 필수 입력입니다."

        if not is_valid_phone(phone):
            return False, "연락처는 숫자만 10~11자리로 입력해주세요."

        if first_visit_date and not is_valid_date(first_visit_date):
            return False, "첫 방문일은 YYYY-MM-DD 형식으로 입력해주세요."

        if self.customer_repository.exists_by_phone(phone):
            return False, "이미 등록된 연락처입니다."

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        customer = Customer(
            customer_id=None,
            name=name,
            phone=phone,
            gender=gender,
            first_visit_date=first_visit_date,
            note=note,
            caution=caution,
            created_at=now,
            updated_at=now
        )

        self.customer_repository.add_customer(customer)
        return True, "고객 정보가 저장되었습니다."

    def get_all_customers(self) -> list[Customer]:
        customers = self.customer_repository.get_all_customers()
        print("service customers count:", len(customers))
        return customers