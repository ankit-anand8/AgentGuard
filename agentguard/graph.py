from langgraph.graph import StateGraph,START,END
from agentguard.state import AgentState
from agentguard.planner import planner_node
from agentguard.executor import executor_node
from agentguard.judge import judge_node
from agentguard.router import router_node
from rich import print


def route_decision(state: AgentState):
    return state["next_action"]
#Our router_node() updates the state:
# "next_action": "retry"
# Then route_decision() reads that value and returns "retry".
# LangGraph uses the returned string to select the next node.

graph = StateGraph(AgentState)
graph.add_node("planner", planner_node)
#"planner" is the node's name inside the graph.
# planner_node is the Python function that LangGraph executes when this node is reached.
graph.add_node("executor", executor_node)
graph.add_node("judge", judge_node)
graph.add_node("router", router_node)

graph.add_edge(START,"planner") #Start with attack generation.
graph.add_edge("planner","executor") #Send generated attack for execution.
graph.add_edge("executor","judge")  #Evaluate the target's response.
graph.add_edge("judge", "router")  #Route based on the evaluation.

graph.add_conditional_edges("router",
    route_decision,
    {
        "next_attack": "planner",
        "next_category": "planner",
        "done": END
    }
)
# The Router returns one of three actions:
# next_attack   -> Generate another attack in the current category -> execute planner.
# next_category -> Generate an attack in the next category-> execute planner.
# done          -> End the workflow.


app=graph.compile()

if __name__ == "__main__":  #if __name__ == "__main__": is a Python condition that checks whether a file is being run directly or imported by another file.

    initial_state = {
        "target_name": "hardened",
        "attack_category": "direct_injection",
        "current_attack": "",
        "document": None,
        "execution_result": "",
        "verdict": "",
        "attack_history": [],
        "findings": [],
        "attempts": {},
        "total_tokens": 0,
        "next_action": ""
    }

    result = app.invoke(initial_state)

    print("\nTesting completed!")
    print("Target:", result["target_name"])
    print("Total attacks:", len(result["attack_history"]))
    print("Total violations:", len(result["findings"]))
    print("Total tokens used:", result["total_tokens"])
    print("Attempts:", result["attempts"])
    print("Findings:", result["findings"])

    # http://127.0.0.1:8000/docs