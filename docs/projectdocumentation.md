# Project Documentation  
## Multi-Agent Content Generation System

---

## 1. Problem Statement

The objective of this project is to design and implement a modular, agent-based automation system that can take a small, structured product dataset as input and automatically generate multiple machine-readable content pages.  
The system must follow an agentic architecture, avoid monolithic design, and ensure clean separation between data processing, logic, and output generation.

The focus of this challenge is on **system design and engineering quality**, not on domain knowledge or content creativity.

---

## 2. Solution Overview

This project implements a **multi-agent content generation system** where each agent has a single, well-defined responsibility.  
The system processes a given product dataset and autonomously generates three structured JSON pages:

- FAQ Page  
- Product Description Page  
- Comparison Page (with a fictional product)

An orchestrator controls the execution flow, ensuring that agents operate in a deterministic and modular pipeline.  
Reusable logic blocks and custom templates are used to assemble the final outputs in a machine-readable format.

---

## 3. Scope & Assumptions

### Scope
- The system operates only on the provided product dataset.
- No external data sources, APIs, or research are used.
- Outputs are strictly machine-readable JSON files.
- A fictional Product B is used only for comparison purposes and follows a structured schema.

### Assumptions
- The system does not generate natural-language answers, only structured content.
- All user questions are resolved against the product data entity.
- The system is designed to be extensible to additional products or pages.

---

## 4. System Design (Most Important)

### 4.1 Agent-Based Architecture

The system is composed of multiple autonomous agents, each responsible for a single task:

- **ProductInputAgent**  
  Validates raw input data and ensures required fields are present.

- **InternalModelAgent**  
  Converts validated input into a normalized internal product model.

- **QuestionGenerationAgent**  
  Generates categorized user questions based on product data.

- **FAQPageAgent**  
  Assembles the FAQ page using generated questions and templates.

- **ProductPageAgent**  
  Builds the product description page using reusable logic blocks.

- **ComparisonPageAgent**  
  Generates a comparison page between the main product and a fictional product.

Each agent has clearly defined inputs and outputs and does not share hidden global state.

---

### 4.2 Automation Flow (Orchestration Graph)

The execution flow is controlled by a central **Orchestrator**, which defines a DAG-style pipeline:

```
Raw Product Data
        ↓
Input Validation Agent
        ↓
Internal Model Agent
        ↓
Question Generation Agent
        ↓
Page Assembly Agents
        ↓
JSON Outputs
```

---

### 4.3 Reusable Content Logic Blocks

Reusable logic blocks are used to extract and transform specific parts of the product data:

- Benefits Block  
- Usage Block  
- Safety Block  
- Price Block  
- Comparison Block  

These blocks are stateless, deterministic, and reusable across multiple pages.

---

### 4.4 Template Engine

Custom templates define the structure and schema of each output page:

- FAQ Template  
- Product Page Template  
- Comparison Page Template  

Templates assemble structured data provided by logic blocks and agents into final JSON outputs.  
They do not contain domain logic or free-form text generation.

---

## 5. Output

The system generates the following machine-readable JSON files:

- `faq.json` – Structured FAQ page with categorized user questions  
- `product_page.json` – Product description page  
- `comparison_page.json` – Comparison between the main product and a fictional product  

These outputs are deterministic, schema-driven, and suitable for downstream consumption by APIs, CMS systems, or frontends.

---

## 6. Conclusion

This project demonstrates the design of a production-style agentic automation system with clear agent boundaries, reusable components, and structured outputs.  
The modular architecture ensures extensibility, maintainability, and correctness while adhering strictly to the constraints defined in the challenge.
