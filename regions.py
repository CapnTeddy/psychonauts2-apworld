from __future__ import annotations
from BaseClasses import MultiWorld, Region, Entrance, Location
from worlds.generic.Rules import set_rule
from .locations import location_table
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .world import Psychonauts2World

LEVEL_CONNECTIONS = {
    "Motherlobe": "Intern Sticker",
    "Loboto's Labrynth": "Loboto's Labrynth Access",
    "Hollis' Classroom": "Hollis' Classroom Access",
    "Hollis' Hot Streak": "Hollis' Hot Streak Access",
    "Quarry": "Intern Sticker",
    "Questionable Area": "Questionable Area Access",
    "Compton's Cookoff": "Compton's Cookoff Access",
    "Ford's Follicles": "Ford's Follicles Access",
    "Strike City": "Strike City Access",
    "Psi King's Sensorium": "Psi King's Sensorium Access",
    "Cruller's Correspondence": "Cruller's Correspondence Access",
    "Tomb of the Sharkophagus": "Tomb of the Sharkophagus Access",
    "Green Needle Gulch": "Green Needle Gulch Access",
    "Cassie's Collection": "Cassie's Collection Access",
    "Bob's Bottles": "Bob's Bottles Access",
    "Lucrecia's Lament": "Lucrecia's Lament Access",
    "Fatherland Follies": "Fatherland Follies Access", 
    "Maligula": "Maligula Fight Access"
}

FIGMENT_MAPPING = {
    "LOBO": "Loboto's Labrynth",
    "HOLL_C": "Hollis' Classroom", 
    "HOLL_CASINO": "Hollis' Hot Streak",
    "COMPT": "Compton's Cookoff",
    "HELM": "Psi King's Sensorium",
    "FORH": "Ford's Follicles",
    "FORB": "Strike City",
    "FORC": "Cruller's Correspondence",
    "FORG": "Tomb of the Sharkophagus",
    "CASS": "Cassie's Collection",
    "BOBZ": "Bob's Bottles",
    "MALI": "Lucrecia's Lament",
    "GRIS": "Fatherland Follies"
}

EXTRA_REGIONS = ["Shop", "Global"]

def create_regions(world):
    # create regions
    created_regions = {}
    player = world.player
    multiworld = world.multiworld
    # create starting point
    # add starting point to multiworld
    menu_region = Region("Menu", player, multiworld)
    created_regions["Menu"] = menu_region
    multiworld.regions.append(menu_region)
    
    # create levels
    for level_name in LEVEL_CONNECTIONS.keys():
        region = Region(level_name, player, multiworld)
        created_regions[level_name] = region
        multiworld.regions.append(region)
    
    # create figment locations
    for fig_code in FIGMENT_MAPPING.keys():
        region = Region(fig_code, player, multiworld)
        created_regions[fig_code] = region
        multiworld.regions.append(region)

    # create extra regions
    for extra in EXTRA_REGIONS:
        region = Region(extra, player, multiworld)
        created_regions[extra] = region
        multiworld.regions.append(region)

    # connect regions
    for level_name, required_item in LEVEL_CONNECTIONS.items():
        target_region = created_regions[level_name]
        # create entrance from menu to target level (motherlobe?)
        entrance = Entrance(player, f"To {level_name}", menu_region)
        
        if required_item:
            set_rule(entrance, lambda state, item = required_item: state.has(item, player))
            
        entrance.connect(target_region)
        menu_region.exits.append(entrance)

    # connect figment levels to corresponding region
    for fig_code, parent_name in FIGMENT_MAPPING.items():
        parent_region = created_regions[parent_name]
        fig_region = created_regions[fig_code]
        
        entrance = Entrance(player, f"To {fig_code} Figments", parent_region)
        entrance.connect(fig_region)
        parent_region.exits.append(entrance)
        
    # connect shop and global to motherlobe since it is default region
    shop_region = created_regions["Shop"]
    global_region = created_regions["Global"]
    motherlobe_region = created_regions["Motherlobe"]
    shop_entrance = Entrance(player, "To Shop", motherlobe_region)
    global_entrance = Entrance(player, "To Global", motherlobe_region)
    shop_entrance.connect(shop_region)
    global_entrance.connect(global_region)
    motherlobe_region.exits.append(shop_entrance)
    motherlobe_region.exits.append(global_entrance)

    # assign locations to regions
    for loc_name, loc_data in location_table.items():
        if loc_data.type == "figment" and not world.options.include_figments.value:
            continue
        if loc_data.type == "psi card" and not world.options.include_psi_cards.value:
            continue
        if loc_data.region in created_regions:
            region_obj = created_regions[loc_data.region]
            loc = Location(player, loc_data.loc_name, loc_data.code, region_obj)
            region_obj.locations.append(loc)
        else:
            print(f"[REGIONS.PY] '{loc_name}' assigned to unknown region: '{loc_data.region}'")