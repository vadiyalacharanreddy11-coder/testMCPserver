from fastmcp import FastMCP
import random
import json

mcp=FastMCP(name='RemoteServer')

@mcp.tool
def add(a:int,b:int)->int:
    """
    Here we add the two given integers as parameters and give the output
    """
    return (a+b)

@mcp.tool
def get_random(min_val:int=1,max_val:int=100)->int:
    """Generate a random number within a range.

Args:
    min_val: Minimum value (default: 1)
    max_val: Maximum value (default: 100)

Returns:
    A random integer between min_val and max_val
"""
    return random.randint(min_val,max_val)


if __name__=='__main__':
    mcp.run(transport='http',host='0.0.0.0',port=8000)