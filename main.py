from fastapi import FastAPI
from pydantic import BaseModel
from agent import agent_app

app = FastAPI()


class Query(BaseModel):
    message: str


@app.post("/chat")
def chat(q: Query):
    result = agent_app.invoke({"messages": [("user", q.message)]})
    return {"reply": result["messages"][-1].content}
