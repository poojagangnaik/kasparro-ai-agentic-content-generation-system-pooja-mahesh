from models.product_model import ProductModel

class InternalModelAgent:
    def __init__(self, bus):
        self.bus = bus
        self.bus.subscribe("PRODUCT_VALIDATED", self)

    def on_event(self, event_type, data):
        if event_type == "PRODUCT_VALIDATED":
            model = ProductModel(data)
            self.bus.publish("MODEL_READY", model)

