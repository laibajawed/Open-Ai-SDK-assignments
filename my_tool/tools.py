from agents import function_tool


@function_tool
def hello():
    """
    say hello
    """
    return "hello"
@function_tool
def add(a: int , b:int) -> int:
    """
    return the sum of 2 numbers

    Args :
        a:int
        b:int
        c:res
    """
    print("Add Tool has been called")
    return a+b