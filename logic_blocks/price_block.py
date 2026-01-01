def generate_price_block(product):
    """
    Extracts pricing information.
    """
    return {
        "price": product.price,
        "currency": "INR"
    }
