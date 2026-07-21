class Jewellery:
    def __init__(self, item_id, name, category, weight, price):
        self.item_id = item_id
        self.name = name
        self.category = category
        self.weight = weight
        self.price = price

    def to_dict(self):
        return {
            "ID": self.item_id,
            "Name": self.name,
            "Category": self.category,
            "Weight": self.weight,
            "Price": self.price,
        }