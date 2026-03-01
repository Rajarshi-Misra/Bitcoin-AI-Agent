from typing import TypedDict, List, Optional, Any
from langgraph.graph import StateGraph, END
from bitcoin_agent.tools.portfolio import PortfolioTool
from bitcoin_agent.services.vector_service import vector_service
from bitcoin_agent.utils.prompt import build_system_prompt
from together import Together
import re

class ChatState(TypedDict):
    user_id: int
    conversation_id: int
    message: str
    rag_context: Optional[str]
    tool_output: Optional[str]
    llm_response: Optional[str]
    final: Optional[str]
    intent: Optional[str]

class ChatGraph:
    def __init__(self, db, together_client: Together):
        self.db = db
        self.client = together_client
        self.portfolio_tool = PortfolioTool(db)
        self.graph = self._build_graph()

    def rag_node(self, state: ChatState):
        message = state["message"]

        if any(key in message.lower() for key in ["bitcoin", "btc", "blockchain"]):
            context = vector_service.search_similar(self.db, message)
            return {"rag_context": context}

        return {"rag_context": None}
    
    def planner_node(self, state: ChatState):
        message = state["message"].lower()

        if "bought" in message:
            return {"intent": "portfolio"}
        return {"intent": "chat"}
    
    def portfolio_node(self, state: ChatState):
        message = state["message"]

        amount_match = re.search(r"(\d+\.?\d*)\s*btc", message.lower())
        price_match = re.search(r"(\d+\.?\d*)", message)

        if not amount_match or not price_match:
            return {"tool_output": "Could not parse transaction."}

        amount = float(amount_match.group(1))
        price = float(price_match.group(1))

        result = self.portfolio_tool.add_transaction(
            state["user_id"], amount, price
        )

        return {"tool_output": result}
    
    def llm_node(self, state: ChatState):
        system_prompt = build_system_prompt(state.get("rag_context"))

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": state["message"]},
        ]

        response = self.client.chat.completions.create(
            model="meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo",
            messages=messages,
            max_tokens=150,
            temperature=0.7,
        )

        return {"llm_response": response.choices[0].message.content}
    
    def response_node(self, state: ChatState):
        if state.get("tool_output"):
            return {"final": state["tool_output"]}

        return {"final": state.get("llm_response")}
    
    def debug_node(self, state):
        print("STATE:", state)
        return {}
    
    def _build_graph(self):
        workflow = StateGraph(ChatState)

        workflow.add_node("planner", self.planner_node)
        workflow.add_node("debug", self.debug_node)
        workflow.add_node("rag", self.rag_node)
        workflow.add_node("portfolio", self.portfolio_node)
        workflow.add_node("llm", self.llm_node)
        workflow.add_node("response", self.response_node)

        workflow.set_entry_point("planner")

        workflow.add_conditional_edges(
            "planner",
            lambda state: state["intent"],
            {
                "portfolio": "portfolio",
                "chat": "debug",
            },
        )

        workflow.add_edge("debug", "rag")
        workflow.add_edge("rag", "llm")
        workflow.add_edge("portfolio", "response")
        workflow.add_edge("llm", "response")
        workflow.add_edge("response", END)

        return workflow.compile()
    
    def invoke(self, state: ChatState):
        return self.graph.invoke(state)