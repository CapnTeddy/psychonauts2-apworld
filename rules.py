from BaseClasses import MultiWorld
from worlds.generic.Rules import set_rule

from .requirements_data import location_requirements 

def parse_logic_string(rule_string: str, player: int):
    def logic_func(state):
        # Split by comma for AND conditions
        and_conditions = [cond.strip() for cond in rule_string.split(",")]
        
        for condition in and_conditions:
            # Handle OR conditions within the AND blocks
            if " or " in condition:
                or_items = [item.strip() for item in condition.split(" or ")]
                # If the player doesn't have at least one of the OR items, logic fails
                if not any(state.has(item, player) for item in or_items):
                    return False
            else:
                # Standard AND condition
                if not state.has(condition, player):
                    return False
        return True
    return logic_func

def set_rules(multiworld: MultiWorld, player: int):
    # apply rules to all locations
    for loc_name, req_string in location_requirements.items():
       if not req_string or str(req_string) == "nan" or str(req_string) == "None":
           continue # No requirements, inherently accessible
           
       try:
           # grab the location
           location = multiworld.get_location(loc_name, player)
           rule_func = parse_logic_string(req_string, player)
           set_rule(location, rule_func)
       except KeyError:
           # If the location is missing
           print(f"Warning: Location '{loc_name}' was skipped because it couldn't be found on the map.")
# 
    ## for goal logic
    multiworld.completion_condition[player] = lambda state: True #state.has("Nick_StoryComplete", player)