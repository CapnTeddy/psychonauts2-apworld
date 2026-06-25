from worlds.AutoWorld import World
from BaseClasses import Item
from .items import item_table, ItemData
from .locations import location_table
from .regions import create_regions
from .rules import set_rules

class Psychonauts2World(World):
    """Psychonauts 2 Archipelago Randomizer"""
    
    game = "Psychonauts 2"
    
    # dictionaries to map names to IDs
    item_name_to_id = {name: data.code for name, data in item_table.items()}
    location_name_to_id = {name: data.code for name, data in location_table.items()}
    
    def create_regions(self):
        create_regions(self.multiworld, self.player)

    def create_items(self):
        # fill the item pool
        item_pool = []
        for name, data in item_table.items():
            # TODO: use 'Max_Quantity' column for logic and cleanup 
            item = Item(name, data.classification, data.code, self.player)
            if name == "Intern Sticker":
                self.multiworld.push_precollected(item)
            else:
                item_pool.append(item)
            
        # calc diff
        total_locations = len(self.multiworld.get_unfilled_locations(self.player))
        total_items = len(item_pool)
        filler_needed = total_locations - total_items

        print(f"{total_locations} Locations | {total_items} Items \n")

        if filler_needed > 0:
            print(f"Adding {filler_needed} filler items to balance the pool")
            
            # list of filler items
            filler_options = [
                "25 Psitanium",
                "50 Psitanium",
                "100 Psitanium",
                "Half-A-Mind",
                "Nugget"
            ]
            
            for _ in range(filler_needed):
                # random item from the list using AP's seeded randomizer
                filler_name = self.random.choice(filler_options)
                filler_data = item_table.get(filler_name)
                
                if filler_data:
                    item = Item(filler_name, filler_data.classification, filler_data.code, self.player)
                    item_pool.append(item)
                else:
                    # catch typos
                    print(f"Warning: '{filler_name}' is missing from the item table")
                    
        elif filler_needed < 0:
            excess_amount = abs(filler_needed)
            print(f"Warning: {excess_amount} excess items")
            
            # Find all items in the pool that are marked as Filler
            from BaseClasses import ItemClassification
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

    def set_rules(self):
        #  from rules.py
        set_rules(self.multiworld, self.player)