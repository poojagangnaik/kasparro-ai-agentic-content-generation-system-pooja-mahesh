from data.input_product import PRODUCT_DATA
from data.product_b import PRODUCT_B

from agent_bus import MessageBus
from orchestrator import Orchestrator
from output_collector import OutputCollector

from agents.input_agent import ProductInputAgent
from agents.model_agent import InternalModelAgent
from agents.question_agent import QuestionGenerationAgent
from agents.faq_agent import FAQPageAgent
from agents.product_page_agent import ProductPageAgent
from agents.comparison_agent import ComparisonPageAgent


def main():
    bus = MessageBus()

    # Register agents (event-driven)
    ProductInputAgent(bus)
    InternalModelAgent(bus)
    QuestionGenerationAgent(bus)
    FAQPageAgent(bus)
    ProductPageAgent(bus)
    ComparisonPageAgent(bus, PRODUCT_B)

    collector = OutputCollector(bus)

    orchestrator = Orchestrator()
    orchestrator.bus = bus
    orchestrator.start(PRODUCT_DATA)

    import json
    json.dump(collector.results["FAQ_READY"], open("faq.json", "w"), indent=2)
    json.dump(collector.results["PRODUCT_PAGE_READY"], open("product_page.json", "w"), indent=2)
    json.dump(collector.results["COMPARISON_PAGE_READY"], open("comparison_page.json", "w"), indent=2)


if __name__ == "__main__":
    main()
