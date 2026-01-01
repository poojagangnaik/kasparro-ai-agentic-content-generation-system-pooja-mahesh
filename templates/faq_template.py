def faq_template(product_name: str, questions: dict) -> dict:
    """
    Defines the structure of an FAQ page.
    """
    faq_items = []

    for category, qs in questions.items():
        for q in qs:
            faq_items.append({
                "category": category,
                "question": q,
                "answer_source": product_name
            })

    return {
        "page_type": "faq",
        "product": product_name,
        "items": faq_items
    }
