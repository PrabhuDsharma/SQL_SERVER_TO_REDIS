from sqlalchemy import create_engine
from dotenv import load_dotenv
import pandas as pd
import os
import sys
sys.path.append(os.path.abspath("."))


def get_engine():
    load_dotenv()
    server   = os.getenv("SQL_SERVER")
    database = os.getenv("SQL_SERVER_DB")
    driver   = os.getenv("SQL_DRIVER")
    connection_string = (
        f"mssql+pyodbc://{server}/{database}"
        f"?driver={driver}&trusted_connection=yes"
    )
    return create_engine(connection_string)

def extract_table(engine, schema, table):
    # Get all columns and their data types
    col_query = f"""
        SELECT COLUMN_NAME, DATA_TYPE
        FROM INFORMATION_SCHEMA.COLUMNS
        WHERE TABLE_SCHEMA = '{schema}'
        AND TABLE_NAME = '{table}'
    """
    cols_df = pd.read_sql(col_query, engine)
    
    # Build SELECT list - convert geography/geometry to text
    columns = []
    for _, row in cols_df.iterrows():
        if row['DATA_TYPE'] in ('geography', 'geometry'):
            columns.append(f"{row['COLUMN_NAME']}.ToString() AS {row['COLUMN_NAME']}")
        else:
            columns.append(row['COLUMN_NAME'])
    
    select_cols = ", ".join(columns)
    query = f"SELECT {select_cols} FROM {schema}.{table}"
    
    df = pd.read_sql(query, engine)
    return df

def close_engine(engine):
    engine.dispose()

if __name__ == "__main__":
    # create engine
    engine = get_engine()
    print("✅ Connected to SQL Server successfully!")
    
    # extract one table
    df = extract_table(engine, "Sales", "Customers")
    print(f"✅ Extracted {len(df)} rows from Sales.Customers")
    print(df.head())
    
    # close engine
    close_engine(engine)
    print("✅ Connection closed!")

    from src.transform import save_to_csv

# after extracting
    df = extract_table(engine, "Sales", "Customers")
    save_to_csv(df, "Sales", "Customers")