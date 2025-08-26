import asyncio
from agents import OutputGuardrailTripwireTriggered, Runner, set_tracing_disabled,InputGuardrailTripwireTriggered
from guardrails import general_agent

set_tracing_disabled(True)

# res = Runner.run_sync(
#     starting_agent=assistant,
#     input="What is 10+10",
#     )

# print(res.final_output)

