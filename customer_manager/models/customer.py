from dataclasses import dataclass
from typing import Optional


@dataclass
class Customer:
    customer_id: Optional[int]
    name: str
    phone: str
    gender: str
    first_visit_date: str
    note: str
    caution: str
    created_at: str
    updated_at: str