import pandas as pd

EXCEL_FILE = "../Sheets/Psychonauts 2 Items_Checks with Actors and Component Paths.xlsx"

def generate_requirements(xls):
    print("Generating requirements_data.py")
    df_checks = pd.read_excel(xls, sheet_name='Psychonauts_2_Check_List')
    df_figments = pd.read_excel(xls, sheet_name='Psychonauts_2_FigmentCheck_List')
    
    with open("../requirements_data.py", "w") as f:
        f.write("# Auto-generated logic requirements\n\n")
        f.write("location_requirements = {\n")
        
        # Standard Checks
        for index, row in df_checks.iterrows():
            if pd.isna(row.get('Check')):
                continue
            check_name = str(row['Check']).replace('"', '\\"')
            req = str(row.get('Item_Required', ''))
            
            # drop NaN or empty, no requirements
            if req == 'nan' or not req.strip():
                req_str = 'None'
            else:
                req_str = f'"{req}"'
                
            f.write(f'    "{check_name}": {req_str},\n')
            
        # Figment Checks
        for index, row in df_figments.iterrows():
            if pd.isna(row.get('Check')):
                continue
            check_name = str(row['Check']).replace('"', '\\"')
            req = str(row.get('Requirement', ''))
            
            if req == 'nan' or not req.strip():
                req_str = 'None'
            else:
                req_str = f'"{req}"'
                
            f.write(f'    "{check_name}": {req_str},\n')
            
        f.write("}\n")
    print("Finished requirements_data.py!")

if __name__ == "__main__":
    xls = pd.ExcelFile(EXCEL_FILE)
    generate_requirements(xls)