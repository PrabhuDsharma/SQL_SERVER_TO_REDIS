import os
import pandas as pd
from datetime import datetime

def save_to_csv(df, schema, table):
    # 1. folder path
    folder = "data/"
    
    # 2. create folder if doesn't exist
    os.makedirs(folder, exist_ok=True)
    
    # 3. filename with date
    date_str = datetime.now().strftime("%Y-%m-%d")
    filename = f"{schema}_{table}_{date_str}.csv"
    filepath = os.path.join(folder, filename)
    
    # 4. save to csv
    df.to_csv(filepath, index=False)
    
    # 5. print success
    print(f"✅ Saved {len(df)} rows to {filepath}")
    
    # 6. return path
    return filepath