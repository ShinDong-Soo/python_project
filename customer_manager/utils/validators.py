# 사용자가 입력한 값이 비어있는지, 전화번호 형식이 맞는지, 날짜 형식이 맞는지 검사하는 도우미 함수 모음

import re


def is_empty(value: str) -> bool:
    return not value.strip()


def is_valid_phone(phone: str) -> bool:
    pattern = r"^\d{10,11}$"
    return re.match(pattern, phone) is not None


def is_valid_date(date_text: str) -> bool:
    pattern = r"^\d{4}-\d{2}-\d{2}$"
    return re.match(pattern, date_text) is not None