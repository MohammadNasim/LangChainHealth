from dotenv import load_dotenv
from langgraph.graph import StateGraph, MessagesState, START, END
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

SYSTEM = (
    "You are a medical coding assistant. Given a patient's description of their "
    "health issue, suggest the most relevant CPT/HCPCS procedure codes with short "
    "descriptions. End with a note that this is informational, not medical advice."
)


def agent(state: MessagesState):
    messages = [("system", SYSTEM)] + state["messages"]
    return {"messages": [llm.invoke(messages)]}


graph = StateGraph(MessagesState)
graph.add_node("agent", agent)
graph.add_edge(START, "agent")
graph.add_edge("agent", END)
agent_app = graph.compile()
