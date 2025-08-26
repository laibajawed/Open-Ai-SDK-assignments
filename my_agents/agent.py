from agents import Agent
from gemini_config import MODEL
from my_tool.tools import hello,add

assistant =Agent(
    name="assistant",
    instructions=""" you are a helpful assistant """,
    model=MODEL,
    tools=[hello, add]
)