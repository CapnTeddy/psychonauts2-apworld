import pandas as pd

# --- CONFIGURATION ---
MASTER_EXCEL_FILE = "./Sheets/Psychonauts 2 Items_Checks with Actors and Component Paths.xlsx" # Update this to your exact Excel file name
SHEET_ITEMS = "Psychonauts_2_Item_List"
SHEET_CHECKS = "Psychonauts_2_Check_List"
SHEET_FIGMENTS = "Psychonauts_2_FigmentCheck_List"
BASE_ID = 20210825000 

# Lowercased keys for case-insensitive matching
CLASSIFICATION_MAP = {
    "progression": "ItemClassification.progression",
    "important": "ItemClassification.progression",
    "useful": "ItemClassification.useful",
    "normal": "ItemClassification.filler",
    "junk": "ItemClassification.filler",
    "trap": "ItemClassification.trap"
}

def safe_str(value, default="null") -> str:
    # converts pandas values to strings
    if pd.isna(value) or str(value).strip().lower() in ['nan', 'none', '']:
        return default
    return str(value).strip().replace('"', '\\"')

def is_valid_path(path_str: str) -> bool:
    # checks if a generated path is valid
    invalid_paths = ['null', 'nan', 'none', '-']
    return path_str.lower() not in invalid_paths

def generate_items() -> int:
    print("Generating items.py")
    df_items = pd.read_excel(MASTER_EXCEL_FILE, sheet_name=SHEET_ITEMS)
    
    # Safe Drop handling: Avoids pandas evaluating the string "False" as True
    if 'Drop' in df_items.columns:
        drop_mask = df_items['Drop'].astype(str).str.strip().str.lower().isin(['true', '1', 'yes', 'y'])
        df_items = df_items[~drop_mask]
        
    current_id = BASE_ID
    
    with open("./items.py", "w", encoding="utf-8") as f:
        f.write("from typing import Dict, NamedTuple\n")
        f.write("from BaseClasses import ItemClassification\n\n")
        f.write("class ItemData(NamedTuple):\n")
        f.write("    code: int\n")
        f.write("    classification: ItemClassification = ItemClassification.filler\n")
        f.write("    type: str\n")
        f.write("    max_quantity: int = 1\n")
        f.write("    item_path: str = \"null\"\n\n")
        f.write("item_table: Dict[str, ItemData] = {\n")
        
        for _, row in df_items.iterrows():
            if pd.isna(row.get('Name')) or str(row.get('Name')).strip() == "":
                continue
                
            name = safe_str(row.get('Name'))
            path = safe_str(row.get('Path Lookup', 'null'))
            if not is_valid_path(path):
                continue
            
            # case insensitive classification matching
            item_type_raw = str(row.get('Item Class', 'normal')).strip().lower()
            classification = CLASSIFICATION_MAP.get(item_type_raw, "ItemClassification.filler")
            type = safe_str(row.get('Item Type'))
            try:
                raw_qty = row.get('Max_Quantity')
                max_quantity = int(raw_qty) if pd.notna(raw_qty) and str(raw_qty).strip() != "" else 1
            except ValueError:
                max_quantity = 1
                
            f.write(f'    "{name}": ItemData({current_id}, {classification}, "{type}", {max_quantity}, "{path}"),\n')
            current_id += 1
            
        f.write("}\n")
        
    print(f"Finished items.py last ID used: {current_id - 1}")
    return current_id

def generate_locations(starting_id: int):
    print("Generating locations.py")    
    
    df_checks = pd.read_excel(MASTER_EXCEL_FILE, sheet_name=SHEET_CHECKS)
    df_figments = pd.read_excel(MASTER_EXCEL_FILE, sheet_name=SHEET_FIGMENTS)
    
    current_id = starting_id
    
    with open("./locations.py", "w", encoding="utf-8") as f:
        f.write("from typing import Dict, NamedTuple\n\n")
        f.write("class LocationData(NamedTuple):\n")
        f.write("    code: int\n")
        f.write("    loc_name: str\n")
        f.write("    type: str\n")
        f.write("    region: str\n")
        f.write("    path: str\n\n")
        f.write("location_table: Dict[str, LocationData] = {\n")
        
        f.write("    # --- Standard Checks ---\n")
        for _, row in df_checks.iterrows():
            if pd.isna(row.get('Check')) or pd.isna(row.get('Location')):
                continue
                
            check_name = safe_str(row.get('Check'))
            loc_name = safe_str(row.get('Name'))
            type = safe_str(row.get('Check Type'))
            region = safe_str(row.get('Location'))
            check_path = safe_str(row.get('Actor Path'))
            
            if not is_valid_path(check_path):
                continue
            
            f.write(f'    "{region} - {loc_name}": LocationData({current_id}, "{check_name}", "{type}", "{region}", "{check_path}"),\n')
            current_id += 1
            
        f.write("\n    # --- Figment Checks ---\n")
        for _, row in df_figments.iterrows():
            if pd.isna(row.get('Check')) or pd.isna(row.get('Level')):
                continue
                
            check_name = safe_str(row.get('Name'))
            loc_name = safe_str(row.get('Name'))
            type = safe_str(row.get('Check Type'))
            region = safe_str(row.get('Level'))
            check_path = safe_str(row.get('Actor Path'))
            
            if not is_valid_path(check_path):
                continue
            
            f.write(f'    "{check_name}": LocationData({current_id}, "{check_name}", "{type}", "{region}", "{check_path}"),\n')
            current_id += 1
            
        f.write("}\n")
        
    print(f"Finished locations.py last ID used: {current_id - 1}")

if __name__ == "__main__":
    try:
        next_id = generate_items()
        generate_locations(next_id)
        print("\nSuccess! items.py and locations.py have been generated.")
    except FileNotFoundError as e:
        print(f"\n[!] File missing! Double-check the MASTER_EXCEL_FILE name:\n{e}")
    except ValueError as e:
        print(f"\n[!] Sheet not found! Ensure your tab names match the configuration exactly:\n{e}")
    except Exception as e:
        print(f"\n[!] Error reading the Excel file or writing outputs:\n{e}")
