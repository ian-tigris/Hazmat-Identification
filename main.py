import pandas as pd
import os

# file string
file_path = 'bigsweep.xlsm'

output_file = 'hazardous_items.csv'

hazmat_keywords = ['lithium', 'cement', 'primer', 'glue', 'adhesive', 'sealant', 'paint', 'aerosol',
                   'cleaner', 'solvent', 'chemical', 'propane', 'butane', 'battery', 'flammable', 'gasoline',
                   'kerosene', 'ethanol', 'isopropyl', 'acetone', 'thinner', 'varnish', 'lacquer', 'resin',
                   'hazard', 'helium', 'hazmat', 'ammonia', 'bleach', 'peroxide', 'acid', 'epoxy', 'paste',
                   'chlorine', 'enamel', 'oleum', 'putty', 'caulk', 'freeze', 'liquid', 'batteries',
                   'wet battery', 'batterywet', 'wetbattery', 'battery wet']


def analyze_inventory(path):

    try:
        df = pd.read_excel(path, engine='openpyxl')

        df.columns = df.columns.astype(str).str.strip()

        required_cols = ['Internal ID','MPN','Brand','Description']
        missing = [col for col in required_cols if col not in df.columns]

        #pattern = '|'.join(hazmat_keywords)
        #mask = df.apply(lambda row: row.astype(str).str.contains(pattern, case=False, na=False).any(), axis=1)
        #^ isof/including

        pattern = r'\b(?:' + '|'.join(hazmat_keywords) + r')\b'
        mask = df.apply(lambda row: row.astype(str).str.contains(pattern, case=False, na=False, regex=True).any(),
                        axis=1)
        # is^

        filtered_df = df[mask]

        if not filtered_df.empty:
            result = filtered_df[required_cols]
            print(f"Found {len(result)} potentially hazardous items.")
            print(result.to_string(index=False))
            result.to_csv(output_file, index=False)
            print(f"\nResults saved to: {os.path.abspath(output_file)}")
        else:
            print("No hazardous items found based on keyword list.")

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    analyze_inventory(file_path)