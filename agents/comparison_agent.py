from logic_blocks.compare_block import compare_products_block
from templates.comparison_template import comparison_page_template

class ComparisonPageAgent:
    def __init__(self, bus, product_b):
        self.bus = bus
        self.product_b = product_b
        self.bus.subscribe("MODEL_READY", self)

    def on_event(self, event_type, product):
        if event_type == "MODEL_READY":
            comparison = compare_products_block(product, self.product_b)
            page = comparison_page_template(comparison)
            self.bus.publish("COMPARISON_PAGE_READY", page)

