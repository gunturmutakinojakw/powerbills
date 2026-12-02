# === Stage 14: Постраничный вывод ===
# Project: PowerBills
from typing import List, Dict, Any


class Page:
    def __init__(self, items, page_number, page_size):
        self.items = items
        self.page_number = page_number
        self.page_size = page_size

    @property
    def total_pages(self):
        return (len(self.items) + self.page_size - 1) // self.page_size


class PaginationParams:
    def __init__(self, page_number: int = 1, page_size: int = 10):
        self.page_number = page_number
        self.page_size = page_size

    def validate(self):
        if self.page_number < 1:
            raise ValueError("Номер страницы должен быть больше нуля")
        if self.page_size < 1:
            raise ValueError("Размер страницы должен быть больше нуля")


def paginate_accounts(accounts: List[Dict[str, Any]],
                      page_number: int = 1,
                      page_size: int = 10) -> Page:
    params = PaginationParams(page_number, page_size)
    params.validate()
    start = (page_number - 1) * page_size
    end = start + page_size
    return Page(accounts[start:end], page_number, page_size)


def build_account_list(accounts: List[Dict[str, Any]],
                       page_number: int = 1,
                       page_size: int = 10) -> Dict[str, Any]:
    page = paginate_accounts(accounts, page_number, page_size)
    return {
        "items": page.items,
        "page_number": page.page_number,
        "page_size": page.page_size,
        "total_pages": page.total_pages,
        "total_count": len(accounts),
    }
