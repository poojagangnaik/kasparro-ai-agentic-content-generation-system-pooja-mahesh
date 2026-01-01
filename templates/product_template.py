def product_page_template(product, benefits, usage, safety, price) -> dict:
    """
    Defines the structure of a product detail page.
    """
    return {
        "page_type": "product_page",
        "name": product.name,
        "concentration": product.concentration,
        "skin_type": product.skin_type,
        "ingredients": product.ingredients,
        "benefits": benefits["benefits"],
        "how_to_use": usage["how_to_use"],
        "side_effects": safety["side_effects"],
        "price": price
    }
