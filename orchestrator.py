from agent_bus import MessageBus

class Orchestrator:
    def __init__(self):
        self.bus = MessageBus()

    def start(self, product_data):
        self.bus.publish("RAW_PRODUCT", product_data)
