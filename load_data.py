import pandas as pd
import sqlite3

listings = pd.read_csv('data/listings.csv.gz', compression='gzip')
listings['price'] = listings['price'].replace(r'[\$,]', '', regex=True).astype(float)

listings_clean = listings.dropna(subset=['price']).copy()
print("Shape after dropping null prices:", listings_clean.shape)

conn = sqlite3.connect('airbnb_tokyo.db')
listings_clean.to_sql('listings_clean', conn, if_exists='replace', index=False)
conn.close()
print("Saved to airbnb_tokyo.db as table 'listings_clean'")