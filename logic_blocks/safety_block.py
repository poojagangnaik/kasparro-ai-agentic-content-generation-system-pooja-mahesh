def generate_safety_block(product):
    """
    Extracts safety and side-effect information.
    """
    return {
        "side_effects": product.side_effects
    }
