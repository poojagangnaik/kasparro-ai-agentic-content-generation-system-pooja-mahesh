def generate_benefits_block(product):
    """
    Extracts benefit-related content from the product model.
    """
    return {
        "benefits": product.benefits
    }
