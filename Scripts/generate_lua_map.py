import re

with open('../items.py', 'r') as file:
    lines = file.readlines()

with open('ap_item_map.lua', 'w') as out:
    out.write("AP_Item_Map = {\n")
    
    for line in lines:
        if "ItemData(" in line:
            match = re.search(r'ItemData\((\d+).*?"([^"]+)"\)', line)
            
            if match:
                item_id = match.group(1)
                ue4_path = match.group(2)
                
                out.write(f'    [{item_id}] = "{ue4_path}",\n')
                
    out.write("}\nreturn AP_Item_Map")

with open('../locations.py', 'r') as file2:
    lines2 = file2.readlines()

with open('ap_loc_map.lua', 'w') as out:
    out.write("AP_Loc_Map = {\n")
    
    for line in lines2:
        if "LocationData(" in line:
            match = re.search(r'LocationData\((\d+).*?"([^"]+)"\)', line)
            
            if match:
                item_id = match.group(1)
                ue4_path = match.group(2)
                
                out.write(f'    ["{ue4_path}"] = {item_id},\n')
                
    out.write("}\nreturn AP_Loc_Map")

print("Successfully generated ap maps")