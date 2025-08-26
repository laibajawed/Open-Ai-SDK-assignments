from agents import Agent, function_tool
from gemini_config import MODEL
from guardrails import output_guardrail_function

@function_tool
def get_weather(location: str) -> str:
    return f"The weather in {location} is sunny."



Weather_Agent = Agent(
    name="Weather Agent",
   instructions="""You are a weather agent. use tool find_weather 
    to get the weather of provided city""",
    handoff_description="get the weather of provided city",
    tools=[get_weather],
    model=MODEL,
    output_guardrails=[output_guardrail_function],
)

