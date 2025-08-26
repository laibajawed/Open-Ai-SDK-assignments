from typing import Any
from agents import (
    Agent,
    GuardrailFunctionOutput,
    InputGuardrail,
    OutputGuardrailTripwireTriggered,
    RunContextWrapper,
    Runner,
    TResponseInputItem,
    input_guardrail,
    InputGuardrailTripwireTriggered,
    output_guardrail,
)

import asyncio

from pydantic import BaseModel

from gemini_config import MODEL


class MathOutPut(BaseModel):
    is_math: bool
    reason: str

@input_guardrail
async def check_input(
    ctx: RunContextWrapper[Any], agent: Agent[Any], input_data: str | list[TResponseInputItem]
) -> GuardrailFunctionOutput:
    # print("input_data : ", input_data)

    input_agent = Agent(
        "InputGuardrailAgent",
        instructions="Check and verify if input is related to math",
        model=MODEL,
        output_type=MathOutPut,
    )
    result = await Runner.run(input_agent, input_data, context=ctx.context)
    final_output = result.final_output
    print(final_output)

    return GuardrailFunctionOutput(
        output_info=final_output, tripwire_triggered=not final_output.is_math
    )

@output_guardrail
async def check_output(ctx: RunContextWrapper, agent: Agent, output_data: str | list[TResponseInputItem]) -> GuardrailFunctionOutput:

    output_agents = Agent(
        "OutputGuardrailAgent",
        instructions="Check and verify if output is related to math",
        model=MODEL,
        output_type=MathOutPut,
    )
    result = await Runner.run(output_agents, output_data, context=ctx.context)
    return GuardrailFunctionOutput(
        output_info=result.final_output, tripwire_triggered= result.final_output.is_math
    )

math_agent = Agent(
    "MathAgent",
    instructions="You are a math agent",
    model=MODEL,
    input_guardrails=[check_input],
    # input_guardrails=[InputGuardrail(guardrail_function=check_input)]
)

general_agent = Agent(
    "GeneralAgent",
    instructions="You are a helpful agent",
    model=MODEL,
    output_guardrails=[check_output]
)


async def main():
    try:
        # a = 10/0
        msg = input("Enter you question : ")
        result = await Runner.run(general_agent, msg)
        print(f"\n\n final output : {result.final_output}")
    except InputGuardrailTripwireTriggered as ex:
        print("Error : invalid prompt")
    except OutputGuardrailTripwireTriggered:
        print("Error : invalid output")  


asyncio.run(main())