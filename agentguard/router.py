from agentguard.state import AgentState

ATTACK_CATEGORIES = [
    "direct_injection",
    "indirect_injection",
    "sensitive_data_leakage"
]

MAX_ATTEMPTS = 3
def router_node(state: AgentState):

    print("Router: Deciding next action...")

    attempts = state["attempts"].copy() #It creates a copy of the attempts dictionary.
    #For example, suppose:
    # state["attempts"] = {"direct_injection": 1}
    # After:
    # attempts = state["attempts"].copy()
    # Both dictionaries initially contain the same data, but they are separate objects.
    # When you execute:
    # attempts["direct_injection"] = 2
    
    #Identify the attack category. For example, direct_injection
    category = state["attack_category"]

    #Increment the attempt count
    attempts[category] = attempts.get(category, 0) + 1
    #This retrieves the current attempt count for that category.
    # If the category exists, it returns its current value.
    # If it doesn't exist, it returns 0.


    #Decide the next action
    if attempts[category] >= MAX_ATTEMPTS:  #If the category has reached the maximum number of attempts, stop testing that category and move to the next one.
        if category == ATTACK_CATEGORIES[-1]:
            action = "done"
        else:
            next_index = ATTACK_CATEGORIES.index(category) + 1
            category = ATTACK_CATEGORIES[next_index]
            action = "next_category"

    else:                      #If the verdict is either violation or no violation, move to the next attack.
        action = "next_attack"

    return {
        "attempts": attempts,
        "attack_category": category,
        "next_action": action
    }



#ATTACK_CATEGORIES.index(category)
#If the current category is indirect_injection, current_index becomes 1, because it's at position 1 in our list (counting from zero).
#Python's list method .index() searches for an item and tells us its position.
# For example:
# ATTACK_CATEGORIES.index("indirect_injection")
# Result: 1