# === Stage 18: Избранное ===
# Project: PowerBills
from datetime import date


class Favorite:
    def __init__(self, bill_id):
        self.bill_id = bill_id
        self.marked = False

    def toggle(self):
        self.marked = not self.marked
        return self.marked

    def is_marked(self):
        return self.marked


class FavoriteRegistry:
    def __init__(self):
        self._favorites = {}

    def add(self, bill_id):
        favorite = self._favorites.get(bill_id)
        if favorite is None:
            favorite = Favorite(bill_id)
            self._favorites[bill_id] = favorite
        favorite.marked = True
        return favorite

    def remove(self, bill_id):
        favorite = self._favorites.get(bill_id)
        if favorite is not None:
            favorite.marked = False
            del self._favorites[bill_id]
        return favorite is not None

    def is_favorite(self, bill_id):
        return Favorite(self._favorites.get(bill_id, Favorite(bill_id))).is_marked()

    def get(self, bill_id):
        return self._favorites.get(bill_id)

    def selected(self):
        return [bill_id for bill_id, favorite in self._favorites.items() if favorite.marked]

    def clear(self):
        self._favorites = {}


def apply_favorite(bill, registry):
    if registry.is_favorite(bill.id):
        bill.marked = True
    else:
        bill.marked = False
    return bill


def is_favorite(bill, registry):
    return registry.is_favorite(bill.id)


def toggle_favorite(bill, registry):
    if registry.is_favorite(bill.id):
        registry.remove(bill.id)
    else:
        registry.add(bill.id)
    return registry.is_favorite(bill.id)


if __name__ == "__main__":
    registry = FavoriteRegistry()
    ids = ["bill-1", "bill-2", "bill-3"]
    for bill_id in ids:
        registry.add(bill_id)
    print("Избранные:", registry.selected())
    registry.remove("bill-2")
    print("Избранные:", registry.selected())
    print("bill-2 в избранном:", registry.is_favorite("bill-2"))
