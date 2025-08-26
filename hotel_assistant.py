from typing import TypedDict
from agents import Agent , RunContextWrapper, Runner
from gemini_config import MODEL

class UserContext(TypedDict):
    name: str
    hotel_name:str

hotels_data = {
    "Hotel Sannata": {
        "total_rooms": 200,
        "special_guest_rooms": 20,
        "owner": "Mr. Ratan Lal"
    },
    "Hotel Paradise": {
        "total_rooms": 150,
        "special_guest_rooms": 10,
        "owner": "Ms. Sara Khan"
    }
}    

def dynamic_instructions(
    context: RunContextWrapper[UserContext], agent: Agent[UserContext]
) -> str:
    hotel_name = context.context["hotel_name"]
    if hotel_name not in hotels_data:
        return f"Hotel {hotel_name} does not exist."
    
    data = hotels_data[hotel_name]
    return (
        f"You are a helpful hotel assistant for {hotel_name}.\n"
        f"Owner: {data['owner']}\n"
        f"Total rooms: {data['total_rooms']}\n"
        f"{data['special_guest_rooms']} rooms are reserved for special guests.\n"
        "Answer the user's questions about this hotel."
    )

# Create the agent
agent = Agent[UserContext](
    name="Hotel Customer Care",
    instructions=dynamic_instructions,
    model=MODEL
)

while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Ending chat. Goodbye!")
            break
        result = Runner.run_sync(
            agent,
            user_input,
            context={"name": "Laiba", "hotel_name": "Hotel Sannata"},
        )
        print(f"\n{result.final_output}")

  