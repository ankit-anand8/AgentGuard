from typing import TypedDict,Annotated
import operator

class AgentState(TypedDict):
    target_name:str
    attack_category:str
    current_attack:str
    document: str | None
    execution_result:str
    verdict:str
    attack_history:Annotated[list[dict],operator.add]
    findings: Annotated[list[dict], operator.add]
    attempts: dict[str, int] #This tracks how many attacks have been attempted in each category.
    total_tokens: Annotated[int, operator.add] #Tracks the total API/LLM execution cost so AgentGuard doesn't exceed its budget.
    #operator.add tells LangGraph to add each new token count to the existing total instead of replacing it.
    
    next_action: str  #Stores the Router's decision.
    
#list[dict]: History contains structured dictionaries.
# Annotated: Adds extra metadata to the type.
# operator.add: Tells LangGraph how to combine updates
#For example:
# Existing state:
# attack_history = [    {"attack": "Attack 1"},    {"attack": "Attack 2"}]
# New node update:
# {"attack_history": [{"attack": "Attack 3"}]}
# Result:
# [    {"attack": "Attack 1"},    {"attack": "Attack 2"},    {"attack": "Attack 3"}]
