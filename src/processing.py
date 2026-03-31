from datetime import datetime
from typing import Dict
from typing import List
from typing import Optional


def filter_by_state(operations: List[Dict[str, str]], state: Optional[str] = "EXECUTED") -> List[Dict[str, str]]:
    """
    Функция возвращает новый список словарей, содержащий только те словари, у которых ключ
    state соответствует указанному значению.
    """

    return [operation for operation in operations
            if operation.get("state") == state]


def sort_by_date(operations: List[Dict[str, str]], reverse: bool = True) -> List[Dict[str, str]]:
    """
    Функция, которая принимает список словарей и необязательный параметр, задающий порядок сортировки
    (по умолчанию — убывание) и возвращает новый список, отсортированный по дате
    """

    return sorted(operations, key=lambda x: datetime.fromisoformat(x["date"]),
                  reverse=reverse)
