from templates.faq_template import faq_template

class FAQPageAgent:
    def __init__(self, bus):
        self.bus = bus
        self.bus.subscribe("QUESTIONS_READY", self)

    def on_event(self, event_type, payload):
        if event_type == "QUESTIONS_READY":
            product = payload["product"]
            questions = payload["questions"]

            faq_page = faq_template(product.name, questions)
            self.bus.publish("FAQ_READY", faq_page)

