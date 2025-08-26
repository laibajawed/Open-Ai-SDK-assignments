from agents import Agent, function_tool
from gemini_config import MODEL
from guardrails import output_guardrail_function

@function_tool
def find_hotel(location: str, date: str) -> str:
    return f"""hotel available on {date} in {location} are following
    - PC Hotel, 1 Night stay rent is 15000, Breakfast included, free parking
    - Marriott, 1 Night stay rent is 13000, Breakfast included, free parking
    - Movenpick, 1 Night stay rent is 14000, Breakfast included, free wifi
    """ 

Hotel_Agent = Agent(
    name="Hotel Agent",
    instructions="You are a hotel agent. Find best and cheap hotel in provided city",
    handoff_description="find hotels in city",
    tools=[find_hotel],
    model=MODEL,  
    output_guardrails=[output_guardrail_function],  
)