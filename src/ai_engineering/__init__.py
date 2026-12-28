from langgraph.graph import END, START, MessagesState, StateGraph


def mock_llm(state: MessagesState):
    return {"messages": [{"role": "ai", "content": "hello world"}]}


def main() -> None:
    print("Hello from ai-engineering!")

    graph = StateGraph(MessagesState)
    graph.add_node(mock_llm)
    graph.add_edge(START, "mock_llm")
    graph.add_edge("mock_llm", END)
    app = graph.compile()

    result = app.invoke({"messages": [{"role": "user", "content": "hi!"}]})
    print(result)
