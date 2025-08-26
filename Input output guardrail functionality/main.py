import asyncio
from agents import Agent, Runner, set_tracing_disabled, InputGuardrailTripwireTriggered, OutputGuardrailTripwireTriggered

# --- Import your specialist agents ---
from my_agents.weather import Weather_Agent
from my_agents.hotel import Hotel_Agent
from my_agents.flight import Flight_Agent
from gemini_config import MODEL 
from guardrails import input_guardrail_function, output_guardrail_function


set_tracing_disabled(True)  # disable tracing for simplicity

# --- Define the triage agent (the receptionist) ---
triage_agent = Agent(
    name="TriageAgent",
    instructions="""
    You are a triage agent. 
    If the user asks about weather, hand off to the weather agent. 
    If they ask about hotels, hand off to the hotel agent. 
    If they ask about flights, hand off to the flight agent. 
    Otherwise, just respond yourself.
    """,
    input_guardrails=[input_guardrail_function],
    
    model=MODEL,
    handoffs=[
        Weather_Agent,
        Hotel_Agent,
        Flight_Agent
    ],
    output_guardrails=[output_guardrail_function],
   
)

# --- Make it possible for specialists to hand back to triage ---
Weather_Agent.handoffs.append(triage_agent)
Hotel_Agent.handoffs.append(triage_agent)
Flight_Agent.handoffs.append(triage_agent)

# --- Main loop ---
async def main():
    start_agent = triage_agent  # always start at the receptionist
    conversation = []  # history of messages

    while True:
        user_prompt = input("enter your query : ")
        if user_prompt.lower() == "exit":
            break

        # add user message to history
        conversation.append({"role": "user", "content": user_prompt})

        try:
            # run the agent with history
            result = await Runner.run(
                start_agent,
                input=conversation,
            )

            # get the last agent that handled the user input
            start_agent = result.last_agent  

            # convert the whole conversation into a list of inputs (like a history)
            conversation = result.to_input_list()  

            # print the bot's reply
            print(result.final_output)

        except InputGuardrailTripwireTriggered as e:
            print(f"🚨 Input guardrail triggered: {e}")
        except OutputGuardrailTripwireTriggered as e:
            print(f"🚨 Output guardrail triggered: {e}")


# --- Run it ---
asyncio.run(main())
