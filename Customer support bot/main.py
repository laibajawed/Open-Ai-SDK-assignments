from my_agents import BotAgent
from agents import OutputGuardrailTripwireTriggered, Runner,InputGuardrailTripwireTriggered,set_tracing_export_api_key, enable_verbose_stdout_logging
from rich import print
from decouple import config
openai_key = config("OPEN_API_KEY")

set_tracing_export_api_key(openai_key)
# enable_verbose_stdout_logging()

try:
    res = Runner.run_sync(
    starting_agent=BotAgent,
    input=" tell me my order status."
    )

    print(res.final_output)
except InputGuardrailTripwireTriggered as e:
    print(f"Warning {e}")   
except OutputGuardrailTripwireTriggered as e:
    print(f"Tripwire output triggered: {e}")
