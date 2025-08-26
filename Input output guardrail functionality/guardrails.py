from pydantic import BaseModel
from agents import (
    Agent,
    GuardrailFunctionOutput,
    InputGuardrailTripwireTriggered,
    OutputGuardrailTripwireTriggered,
    RunContextWrapper,
    Runner,
    TResponseInputItem,
    input_guardrail,
    output_guardrail
)

from gemini_config import MODEL


class ContainIndia(BaseModel):
    contain_india: bool
    reasoning: str

class ContainUS(BaseModel):
    contain_us: bool
    reasoning: str

input_guardrail_agent =Agent(
    name="InputGuardrailAgent",
    instructions="""
    You are an input guardrail agent.
    Your job is to check if the text contains **any city from India only**
    Examples of Indian cities: Mumbai, Delhi, Bangalore, Hyderabad, Chennai, Kolkata
    .""",
    output_type=ContainIndia,
    model= MODEL
)    

@input_guardrail
async def input_guardrail_function(ctx:RunContextWrapper[None],agent:Agent,input :str | list[TResponseInputItem])->GuardrailFunctionOutput:
    result = await Runner.run(
        input_guardrail_agent,
        input,
        context=ctx.context,
    )
    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=result.final_output.contain_india,
    )

output_guardrail_agent =Agent(
    name="OutputGuardrailAgent",
    instructions="""    
    You are an output guardrail agent.

    Your job is to check if the text contains **any city from the United States only**.
    Examples of U.S. cities: New York, Los Angeles, Chicago, Houston, Miami, Dallas,
    Boston, San Francisco, Washington D.C., etc.

    If the city is **not in the U.S. (e.g., Delhi, Dubai, London, Tokyo)**, 
    then respond with contain_us=False.
    """,
    output_type=ContainUS,
    model= MODEL
)

@output_guardrail
async def output_guardrail_function(ctx:RunContextWrapper[None],agent:Agent, output:str | list[TResponseInputItem])->GuardrailFunctionOutput:
    result = await Runner.run(
        output_guardrail_agent,
        input=output,
        context=ctx.context,
    )
    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=result.final_output.contain_us,
    )