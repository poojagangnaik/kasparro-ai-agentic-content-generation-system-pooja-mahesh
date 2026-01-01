def comparison_page_template(comparison_block: dict) -> dict:
    """
    Defines the structure of a comparison page.
    """
    return {
        "page_type": "comparison_page",
        "comparison": comparison_block
    }
