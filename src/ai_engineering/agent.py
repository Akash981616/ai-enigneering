import os

from dotenv import load_dotenv
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from langgraph.prebuilt import create_react_agent

load_dotenv()

api_key = os.getenv("LLM_KEY")
if not api_key:
    raise RuntimeError("LLM_KEY is missing. Set it in .env or export it in your shell.")

model = init_chat_model(
    "openai/gpt-oss-20b",
    model_provider="groq",
    api_key=api_key,
    temperature=0,
)


# Define tools
@tool
def multiply(a: int, b: int) -> int:
    """Multiply `a` and `b`.

    Args:
        a: First int
        b: Second int
    """
    return a * b

@tool
def add(a: int, b: int) -> int:
    """Adds `a` and `b`.

    Args:
        a: First int
        b: Second int
    """
    return a + b

@tool
def divide(a: int, b: int) -> float:
    """Divide `a` and `b`.

    Args:
        a: First int
        b: Second int
    """
    return a / b

# Augment the LLM with tools
tools = [add, multiply, divide]
agent = create_react_agent(model, tools)


def run_agent(prompt: str) -> str:
    result = agent.invoke({"messages": [{"role": "user", "content": prompt}]})
    return result["messages"][-1].content