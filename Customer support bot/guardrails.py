from pydantic import BaseModel
from agents import Agent, RunContextWrapper,GuardrailFunctionOutput, TResponseInputItem,input_guardrail,Runner, output_guardrail
from gemini_config import MODEL

class SentimentGuardrail(BaseModel):
    
    is_order_status: bool
    reasoning: str



@input_guardrail
async def sentiment_guardrail( 
    ctx: RunContextWrapper[None], agent: Agent, input: str | list[TResponseInputItem]
) -> GuardrailFunctionOutput:
    result = await Runner.run(guardrail_agent, input, context=ctx.context)

    return GuardrailFunctionOutput(
        output_info=result.final_output, 
        tripwire_triggered= not result.final_output.is_order_status,
    )


guardrail_agent = Agent(
    name="Guardrail agent",
    instructions=(
        "You are a guardrail agent that checks the sentiment of the input. "
        "If the input is negative or aggressive, you will return a tripwire output. "
        "If the input is neutral or positive, you will return an order status check."
    ),
    model=MODEL,
    output_type=SentimentGuardrail
)