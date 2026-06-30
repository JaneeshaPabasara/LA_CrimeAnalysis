import pandas as pd
import sqlite3

# connect to the database and read the crime data into a pandas dataframe
conn = sqlite3.connect('data/raw/crime.db')
df = pd.read_sql("SELECT * FROM crime_data", conn)

# convert date to datetime
df['DATE OCC'] = pd.to_datetime(df['DATE OCC'])

# check data quality
print('shape',df.shape)
# check date range
print('date range', df['DATE OCC'].min(), 'to', df['DATE OCC'].max())

# check for missing coordinates
bad_coords = df[(df['LAT'] == 0) & (df['LON'] == 0)]
# print information about missing coordinates
print(f'missing coords: {len(bad_coords)} rows ({len(bad_coords)/len(df):.1%})')

# remove rows with missing coordinates
df_geo = df[~((df['LAT'] == 0) & (df['LON'] == 0))]
# save to csv
df_geo.to_csv('data/clean/crime_geo.csv', index=False)
# print information about saved file
print('saved crime_geo.csv with',len(df_geo), 'rows')

