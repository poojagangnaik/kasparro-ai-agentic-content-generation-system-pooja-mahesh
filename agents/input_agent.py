class ProductInputAgent:
    def __init__(self, bus):
        self.bus = bus
        self.bus.subscribe("RAW_PRODUCT", self)

    def on_event(self, event_type, data):
        if event_type == "RAW_PRODUCT":
            self.bus.publish("PRODUCT_VALIDATED", data)
