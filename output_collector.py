class OutputCollector:
    def __init__(self, bus):
        self.results = {}
        bus.subscribe("FAQ_READY", self)
        bus.subscribe("PRODUCT_PAGE_READY", self)
        bus.subscribe("COMPARISON_PAGE_READY", self)

    def on_event(self, event_type, data):
        self.results[event_type] = data
