from agents import function_tool, RunContextWrapper

def custom_error(ctx: RunContextWrapper, err: Exception) -> str:
    return f"{err} in line no 38"

@function_tool(
    is_enabled=True,
    failure_error_function=custom_error
)
def get_order_status(order_id: str) -> dict:
    """
    Get order status through id.
    
    Args:
        order_id (str): The ID of the order to check.
    """

    print("get order status tool fire --->")
    try:
        # Mock database (pretend this came from Stimulus API)
        mock_orders = {
            "123": {"id": "123", "status": "shipped", "expected_delivery": "2025-08-25"},
            "456": {"id": "456", "status": "processing", "expected_delivery": "2025-08-28"},
            "789": {"id": "789", "status": "delivered", "expected_delivery": "2025-08-20"},
        }

        if order_id not in mock_orders:
            raise ValueError(f"Order {order_id} not found")

        return mock_orders[order_id]

    except Exception as e:
        raise
