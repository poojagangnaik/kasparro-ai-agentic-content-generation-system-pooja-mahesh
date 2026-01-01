class ProductModel:
    """
    Internal normalized representation of a product.
    All agents must rely on this model instead of raw input.
    """

    def __init__(self, data: dict):
        self.name = data["name"]
        self.concentration = data.get("concentration")

        self.skin_type = data["skin_type"]
        self.ingredients = data["ingredients"]
        self.benefits = data["benefits"]

        self.how_to_use = data["how_to_use"]
        self.side_effects = data["side_effects"]
        self.price = data["price"]

    def to_dict(self):
        """
        Convert model back to machine-readable dict if needed.
        """
        return {
            "name": self.name,
            "concentration": self.concentration,
            "skin_type": self.skin_type,
            "ingredients": self.ingredients,
            "benefits": self.benefits,
            "how_to_use": self.how_to_use,
            "side_effects": self.side_effects,
            "price": self.price
        }
