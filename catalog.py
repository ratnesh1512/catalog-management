class Item:
    def __init__(self, item_id: str, name: str, price: float, quantity: int, category: str):
        self.item_id = item_id
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category

    def to_dict(self):
        return {
            "item_id": self.item_id,
            "name": self.name,
            "price": self.price,
            "quantity": self.quantity,
            "category": self.category
        }


class Catalog:
    def __init__(self):
        self.items = {}

    def add_item(self, item: Item) -> bool:
        if item.item_id in self.items:
            return False
        self.items[item.item_id] = item
        return True

    def get_item(self, item_id: str):
        return self.items.get(item_id)

    def update_item(self, item_id: str, name: str = None, price: float = None, quantity: int = None, category: str = None) -> bool:
        item = self.get_item(item_id)
        if not item:
            return False
        if name is not None:
            item.name = name
        if price is not None:
            item.price = price
        if quantity is not None:
            item.quantity = quantity
        if category is not None:
            item.category = category
        return True

    def delete_item(self, item_id: str) -> bool:
        if item_id in self.items:
            del self.items[item_id]
            return True
        return False

    def list_items(self):
        return [item.to_dict() for item in self.items.values()]

    def search_by_category(self, category: str):
        return [item.to_dict() for item in self.items.values() if item.category.lower() == category.lower()]


if __name__ == "__main__":
    catalog = Catalog()
    
    # Adding items
    catalog.add_item(Item("1", "Laptop", 1200.00, 5, "Electronics"))
    catalog.add_item(Item("2", "Coffee Maker", 80.00, 10, "Appliances"))
    
    print("All Items:")
    for i in catalog.list_items():
        print(i)
    
    print("\nElectronics:")
    for i in catalog.search_by_category("Electronics"):
        print(i)
