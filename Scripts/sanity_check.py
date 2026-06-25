import pandas as pd

def run_sanity_check():
    # Target the exact Excel file we've been working with
    file_path = "../Sheets/Psychonauts 2 Items_Checks with Actors and Component Paths.xlsx"
    
    print("Loading Psychonauts 2 AP Data...")
    try:
        # Load the two specific sheets directly
        items_df = pd.read_excel(file_path, sheet_name="Psychonauts_2_Item_List")
        checks_df = pd.read_excel(file_path, sheet_name="Psychonauts_2_Check_List")
    except FileNotFoundError:
        print(f"[ERROR] Could not find '{file_path}'. Ensure it is in the same directory.")
        return
    except ValueError as e:
        print(f"[ERROR] Could not find the correct sheets inside the Excel file: {e}")
        return

    # 1. Build a 'Source of Truth' set from the Item List 'Name' column
    # We use a set for incredibly fast lookups
    valid_items = set(items_df['Name'].dropna().astype(str).str.strip())
    
    missing_requirements = []

    print("Scanning location checks for mismatched logic requirements...\n")

    # 2. Iterate through every single location check
    for index, row in checks_df.iterrows():
        check_name = row.get('Check', f"Row {index + 2}")
        requirements_raw = row.get('Item_Required', "")

        # Skip rows that have no logic requirements (e.g., starting items or filler)
        if pd.isna(requirements_raw) or str(requirements_raw).strip() == "":
            continue

        # Split the comma-separated list and strip off leading/trailing spaces
        requirements_list = [req.strip() for req in str(requirements_raw).split(',')]

        # 3. Check each individual requirement against the Source of Truth
        for req in requirements_list:
            if req not in valid_items:
                missing_requirements.append({
                    "Location Check": check_name,
                    "Invalid Requirement": req,
                    "Raw Column String": requirements_raw
                })

    # 4. Output the results
    if not missing_requirements:
        print("✅ SANITY CHECK PASSED: Every single required item maps perfectly to the item pool!")
    else:
        
        for issue in missing_requirements:
            print(f"Check Location : '{issue['Location Check']}'")
            print(f"Missing Item   : '{issue['Invalid Requirement']}'")
            print(f"Raw Data String: [{issue['Raw Column String']}]\n")
            
        print("-" * 60)
        
        # Export a CSV so you can easily track and fix them
        report_df = pd.DataFrame(missing_requirements)
        report_df.to_csv("../Sheets/Failed_Logic_Report.csv", index=False)
        print("A detailed breakdown has been saved to 'Failed_Logic_Report.csv'.")
        print(f"❌ WARNING: Found {len(missing_requirements)} orphaned requirements!")
        print("-" * 60)

if __name__ == "__main__":
    run_sanity_check()