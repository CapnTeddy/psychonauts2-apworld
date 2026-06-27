from worlds.generic.Rules import set_rule
from .locations import location_table
from .requirements_data import location_requirements

def make_rule(required_items: list[str], player: int):
    """
    Helper function to safely capture the required items for a specific location.
    Without this helper, Python's loop late-binding would cause every location 
    to just use the requirements of the very last location in the loop!
    """
    def rule(state):
        # The location requires the player to have ALL items in the required_items list
        return all(state.has(item, player) for item in required_items)
    return rule

def set_rules(multiworld, player):
    # 1. Loop through ONLY the locations that were actually generated for this player
    for loc in multiworld.get_locations(player):
        
        # 2. Get the LocationData so we can find its internal ID (e.g., "ML_PsiCard1_Check")
        loc_data = location_table.get(loc.name)
        if not loc_data:
            continue
            
        internal_name = loc_data.loc_name
        
        # 3. Check if there are logic requirements for this internal name in your parsed data
        req_string = location_requirements.get(internal_name)
        
        if req_string:
            # 4. Parse the string (e.g., "Intern Sticker, Levitation") into a neat list.
            # This splits by comma, removes extra spaces, and completely ignores "NULL"
            required_items = [
                item.strip() 
                for item in req_string.split(',') 
                if item.strip() and item.strip() != "NULL"
            ]
            
            # 5. Apply the rule dynamically if there are valid items required
            if required_items:
                set_rule(loc, make_rule(required_items, player))


# from BaseClasses import MultiWorld
# from worlds.generic.Rules import set_rule

# from .requirements_data import location_requirements 


# def parse_logic_string(rule_string: str, player: int):
#     def logic_func(state):
#         # Split by comma for AND conditions
#         and_conditions = [cond.strip() for cond in rule_string.split(",")]
        
#         for condition in and_conditions:
#             # Handle OR conditions within the AND blocks
#             if " or " in condition:
#                 or_items = [item.strip() for item in condition.split(" or ")]
#                 # If the player doesn't have at least one of the OR items, logic fails
#                 if not any(state.has(item, player) for item in or_items):
#                     return False
#             else:
#                 # Standard AND condition
#                 if not state.has(condition, player):
#                     return False
#         return True
#     return logic_func

# def set_rules(multiworld, player):
#     # Get the specific world instance for this player
#     world = multiworld.worlds[player]

#     # --- Standard Rules (Always apply these) ---
#     loc = multiworld.get_location("Motherlobe Boss Check", player)
#     set_rule(loc, lambda state: state.has("Intern Sticker", player))

#     # --- Figment Rules ---
#     # Only try to apply these rules if the player actually wanted figments!
#     if world.options.include_figments.value:
#         # Now it is safe to loop through and apply figment rules
#         # because you know they were generated in regions.py
#         loc = multiworld.get_location("PKUP_Figment105_13", player)
#         set_rule(loc, lambda state: state.has("Levitation", player))
        
#         # ... rest of your figment rules ...

#     # --- Psi Card Rules ---
#     if world.options.include_psi_cards.value:
#         # Apply Psi Card rules here safely
#         pass
#     # # apply rules to all locations
#     # for loc_name, req_string in location_requirements.items():
#     #    if not req_string or str(req_string) == "nan" or str(req_string) == "None":
#     #        continue # No requirements, inherently accessible
           
#     #    try:
#     #        # grab the location
#     #        location = multiworld.get_location(loc_name, player)
#     #        rule_func = parse_logic_string(req_string, player)
#     #        set_rule(location, rule_func)
#     #    except KeyError:
#     #        # If the location is missing
#     #        print(f"Warning: Location '{loc_name}' was skipped because it couldn't be found on the map.")
# # 
#     ## for goal logic
#     multiworld.completion_condition[player] = lambda state: True #state.has("Nick_StoryComplete", player)