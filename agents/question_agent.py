class QuestionGenerationAgent:
    def __init__(self, bus):
        self.bus = bus
        self.bus.subscribe("MODEL_READY", self)

    def on_event(self, event_type, product):
        if event_type == "MODEL_READY":
            questions = {
                "Informational": [
                    f"What is {product.name}?",
                    "What are the key ingredients?"
                ],
                "Usage": [
                    "How should this product be applied?",
                    "When should it be used?"
                ],
                "Safety": [
                    "Are there any side effects?"
                ],
                "Purchase": [
                    "What is the price of this product?"
                ],
                "Comparison": [
                    "How does this compare to other serums?"
                ]
            }

            self.bus.publish("QUESTIONS_READY", {
                "product": product,
                "questions": questions
            })

