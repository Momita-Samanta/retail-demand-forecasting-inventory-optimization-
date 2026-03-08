import pandas as pd
import sqlite3

# 1. Connect to the database file
conn = sqlite3.connect('favorita_mart.db')
print("Database created. Starting the load...")

# 2. Load the small 'Helper' files first
# These tell us what the items are (Vegetables, Dairy, etc.)
helper_files = ['items.csv', 'stores.csv', 'holidays_events.csv']
for f in helper_files:
    df = pd.read_csv(f)
    # Clean the filename for the table name
    table_name = f.replace('.csv', '')
    df.to_sql(table_name, conn, if_exists='replace', index=False)
    print(f"✅ Loaded {table_name}")

# 3. Load the GIANT 'train.csv' in chunks
# This is the 'Survival' part of the code—it won't crash your RAM
chunksize = 1000000 
for i, chunk in enumerate(pd.read_csv('train.csv', chunksize=chunksize)):
    chunk.to_sql('train', conn, if_exists='append', index=False)
    if i % 5 == 0:
        print(f"⏳ Processed {i} million rows...")

print("🎉 Success! Your SQL Warehouse is ready.")
conn.close()