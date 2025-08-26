from agents import Agent , function_tool
from gemini_config import MODEL
from guardrails import output_guardrail_function

@function_tool
def find_flight(source: str, destination: str, date: str) -> str:
    return f"""flight PK100 available from {source} to {destination} on {date}
    price are 28000 PKR
    """
Flight_Agent = Agent(
    name="Flight Agent",
   instructions="You are a flight agent. Find best and cheap flights between two cities",
    handoff_description="find best flights between two cities",
    tools=[find_flight],
    model=MODEL,  
    output_guardrails=[output_guardrail_function],  
)