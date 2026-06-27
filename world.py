from worlds.AutoWorld import World
from BaseClasses import Item, ItemClassification  # Import core classes here

# Import local data/logic files
from .items import item_table
from .locations import location_table
from .regions import create_regions
from .rules import set_rules
from .options import Psychonauts2Options
from .web_world import Psychonauts2WebWorld



# # list of filler items
# filler_options = [
#     "25 Psitanium",
#     "50 Psitanium",
#     "100 Psitanium",
#     "Half-A-Mind",
#     "Nugget"
# ]

class Psychonauts2World(World):
    """Psychonauts 2 Archipelago Randomizer"""
    
    game = "Psychonauts 2"
    web = Psychonauts2WebWorld()
    options_dataclass = Psychonauts2Options
    options: Psychonauts2Options
    
    # dictionaries to map names to IDs
    item_name_to_id = {name: data.code for name, data in item_table.items()}
    location_name_to_id = {name: data.code for name, data in location_table.items()}
    
    def create_regions(self):
        create_regions(self)

    def create_items(self):
        # fill the item pool
        item_pool = []
        ##TODO: handle dynamic starting items from options
        if self.options.start_with_levitation.value:
            lev_data = item_table["Levitation"]
            self.multiworld.push_precollected(Item("Levitation", lev_data.classification, lev_data.code, self.player))
        
        for name, data in item_table.items():
            if data.type == "psi card" and not self.options.include_psi_cards.value:
                continue           
            # TODO: use 'Max_Quantity' column for logic and cleanup 
            item = Item(name, data.classification, data.code, self.player)
            
            if name == "Intern Sticker": # Start with motherlobe access
                self.multiworld.push_precollected(item)
            else:
                item_pool.append(item)
            
        # calc diff
        total_locations = len(self.multiworld.get_unfilled_locations(self.player))
        total_items = len(item_pool)
        filler_needed = total_locations - total_items

        print(f"{total_locations} Locations | {total_items} Items \n")

        if filler_needed < 0:
            excess_amount = abs(filler_needed)
            print(f"Warning: {excess_amount} excess items")
            
            # Find all items in the pool that are marked as Filler
            # from BaseClasses import ItemClassification
            filler_items = [item for item in item_pool if item.classification == ItemClassification.filler]
            
            # Remove filler items until the pool is balanced
            for i in range(excess_amount):
                if filler_items:
                    item_to_remove = filler_items.pop()
                    item_pool.remove(item_to_remove)
                else:
                    print("CRITICAL: Too many progression items in the pool")
                    break
        # append to mw
        self.multiworld.itempool += item_pool
        
    def get_filler_item_name(self) -> str:
        return self.random.choice(["25 Psitanium", "50 Psitanium", "100 Psitanium", "Half-A-Mind", "Nugget"])
    
    def create_item(self, name: str) -> Item:
        # AP uses this to generate items on the fly
        item_data = item_table[name]
        return Item(name, item_data.classification, item_data.code, self.player)

    def set_rules(self):
        #  from rules.py
        set_rules(self.multiworld, self.player)
