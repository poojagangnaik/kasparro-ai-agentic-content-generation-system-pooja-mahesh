class MessageBus:
    def __init__(self):
        self.subscribers = {}

    def subscribe(self, event_type, agent):
        if event_type not in self.subscribers:
            self.subscribers[event_type] = []
        self.subscribers[event_type].append(agent)

    def publish(self, event_type, payload):
        if event_type in self.subscribers:
            for agent in self.subscribers[event_type]:
                agent.on_event(event_type, payload)
