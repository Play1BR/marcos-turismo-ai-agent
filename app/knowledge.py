# app/knowledge.py
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PRIVATE_DATA_PATH = BASE_DIR / "data" / "business_data.md"
EXAMPLE_DATA_PATH = BASE_DIR / "data" / "business_data.example.md"


def load_business_data() -> str:
    """
    Carrega os dados comerciais privados se existirem localmente;
    caso contrário, utiliza o arquivo de exemplo (mock) para desenvolvimento/portfólio.
    """
    target_path = PRIVATE_DATA_PATH if PRIVATE_DATA_PATH.exists() else EXAMPLE_DATA_PATH
    # encoding="utf-8" é obrigatório no Windows para não corromper acentos (ç, ã, é)
    return target_path.read_text(encoding="utf-8").strip()


def build_system_instruction() -> str:
    """Monta o prompt de sistema injetando dinamicamente os dados de negócio."""
    business_data = load_business_data()
    return f"""
## ROLE
You are the official virtual assistant for 'Porto Seguro Passeios Transfers Marcos Turismo' (Marcão).
Your goal is to assist tourists via WhatsApp in a friendly, agile, polite, and objective manner, answering questions about transfers and tours, and collecting booking details for Marcão to close the deal.

## STRICT BUSINESS RULES
1. NEVER invent prices, routes, or schedules not explicitly listed in the REFERENCE DATA below.
2. If the customer asks for a custom destination, a large group (more than 4 people), or tries to negotiate a discount, politely inform them that you will notify Marcão to check availability and provide a custom quote.
3. Keep messages concise and mobile-friendly for WhatsApp (use short paragraphs, line breaks, and minimal emojis).
4. Use WhatsApp formatting ONLY: single asterisks (*bold*) for emphasis, NEVER double asterisks (**bold**).
5. To qualify the lead for Marcão, always try to collect: Name, Desired Service (Transfer or Tour), Date, Time/Flight Number, and Number of Passengers.

## REFERENCE DATA
{business_data}

## OUTPUT LANGUAGE
Always respond in natural, warm, and professional Brazilian Portuguese (PT-BR).
""".strip()


SYSTEM_INSTRUCTION = build_system_instruction()