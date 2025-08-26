from agents import Agent, ModelSettings
from gemini_config import MODEL
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from guardrails import guardrail_agent, sentiment_guardrail
from tool import get_order_status


HumanAgent = Agent(
    name = "Human Agent",
    instructions= f"""
    You are a human customer support agent. You can answer FAQs, check order status, and handle complex requests. If the customer is upset or confused, you can provide empathetic responses and escalate issues as needed.
    {RECOMMENDED_PROMPT_PREFIX}
    """,
    model = MODEL,


)


BotAgent = Agent(
    name = "bot agent",
    instructions="You are a helpful and polite customer support bot. You can answer FAQs and check order status tool. If the customer is upset, confused, or has a complex request, escalate to the Human Agent.",
    model = MODEL,
    handoff_description="If the customer is upset, confused, or has a complex request, escalate to the Human Agent.",
    handoffs=[HumanAgent],
    tools=[get_order_status],
    input_guardrails=[sentiment_guardrail], 
    model_settings=ModelSettings(
        tool_choice="auto",
         metadata={
        "customer_id": "CUST123",
        "session_id": "SESSION456",
        "channel": "web",
        "priority": "normal"
    }
    )

)
