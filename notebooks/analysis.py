import pandas as pd
import matplotlib.pyplot as plt
import sqlite3

conn = sqlite3.connect('data/clean/crime_clean.db')
df = pd.read_sql("SELECT * FROM crime_geo", conn)
df['DATE OCC'] = pd.to_datetime(df['DATE OCC'])
df['hour'] = df['TIME OCC'] // 100

# TOP 10 CRIME TYPES
print("=== top 10 crime types ===")
print(df['Crm Cd Desc'].value_counts().head(10))

# Victim Age
ages = df[df['Vict Age'] > 0]['Vict Age']
print("=== victim age statistics ===")
print(ages.describe())

# crime by area
print("=== crime by area (TOP 5) ===")
print(df['AREA NAME'].value_counts().head(5))

# Save age histogram
fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(ages, bins=20, color='steelblue', edgecolor='black')
ax.set_xlabel('Victim Age')
ax.set_ylabel('Frequency')
ax.set_title('Distribution of Victim Ages')
plt.show()

# === STEP 3.2 - MONTHLY TREND & FORECAST ===

from prophet import Prophet

monthly = df.resample('ME', on='DATE OCC').size().reset_index()
monthly.columns = ['ds', 'y']

model = Prophet(yearly_seasonality=True, weekly_seasonality=False, daily_seasonality=False)
model.fit(monthly)

future = model.make_future_dataframe(periods=3, freq='ME')
forecast = model.predict(future)

fig2 = model.plot(forecast)
fig2.suptitle('LA Crime Monthly Trend + 3-Month Forecast', fontsize=16)
plt.savefig('notebooks/crime_forecast.png', bbox_inches='tight')
print("Saved forecast plot as 'notebooks/crime_forecast.png'")
print(forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(12))

# === STEP 3.3 - HOUR x DAY OF WEEK HEATMAP ===
import numpy as np
# create hour and day of week columns
df['dow'] = df['DATE OCC'].dt.day_name()

# create a pivot table for heatmap
pivot = df.pivot_table(index='dow', columns='hour', values='DR_NO', aggfunc='count').fillna(0)
days_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
pivot = pivot.reindex(days_order)

# create heatmap using matplotlib
fig3, ax3 = plt.subplots(figsize=(14, 5))
im = ax3.imshow(pivot, cmap='YlOrRd', aspect='auto')
ax3.set_xticks(range(24))
ax3.set_xticklabels(range(24))
ax3.set_yticks(range(7))
ax3.set_yticklabels(days_order)
ax3.set_xlabel('Hour of Day')
ax3.set_title('Crime Frequency by Hour and Day of Week')
plt.colorbar(im, ax=ax3, label='Number of Crimes')
plt.tight_layout()
plt.savefig('notebooks/heatmap.png', bbox_inches='tight')
print("saved heatmap plot as 'heatmap.png'")
print("peak hour : ", df['hour'].value_counts().idxmax(), "with", df['hour'].value_counts().max(), "crimes")

# === STEP 3.4 - CHI-SQUARE TEST: CRIME TYPE vs WEAPON USE ===
from scipy.stats import chi2_contingency

# print the top 5 weapon descriptions for vehicle theft crimes
print(df[df['Crm Cd Desc'] == 'VEHICLE - STOLEN']['Weapon Desc'].value_counts(dropna=False).head(5))
df['weapon_used'] = df['Weapon Desc'].notna() & (df['Weapon Desc'].str.strip() != '')

top5 = df['Crm Cd Desc'].value_counts().head(5).index
subset = df[df['Crm Cd Desc'].isin(top5)]

contingency = pd.crosstab(subset['Crm Cd Desc'], subset['weapon_used'])
print("=== contingency table ===")
print(contingency)

chi2, p, dof, expected = chi2_contingency(contingency)
print(f"\nChi-square: {chi2:.2f}")
print(f"P-value: {p:.6f}")
print(f"Degrees of freedom: {dof}")
if p < 0.05:
    print("Reject the null hypothesis: There is a significant association between crime type and weapon use. - Result: weapon use IS significantly associated with crime type (p < 0.05)")





