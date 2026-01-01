from logic_blocks.benefits_block import generate_benefits_block
from logic_blocks.usage_block import generate_usage_block
from logic_blocks.safety_block import generate_safety_block
from logic_blocks.price_block import generate_price_block
from templates.product_template import product_page_template

class ProductPageAgent:
    def __init__(self, bus):
        self.bus = bus
        self.bus.subscribe("MODEL_READY", self)

    def on_event(self, event_type, product):
        if event_type == "MODEL_READY":
            page = product_page_template(
                product,
                generate_benefits_block(product),
                generate_usage_block(product),
                generate_safety_block(product),
                generate_price_block(product)
            )
            self.bus.publish("PRODUCT_PAGE_READY", page)
