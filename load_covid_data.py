import pandas as pd

# Load the CSV file
df = pd.read_csv("owid-covid-data.csv")

# Preview the data
print(df.head())

columns = [
    'location', 'date', 'total_cases', 'new_cases',
    'total_deaths', 'new_deaths', 'people_vaccinated', 'population'
]
df = df[columns]

# Convert date column to datetime
df['date'] = pd.to_datetime(df['date'])

from sqlalchemy import create_engine

# Create SQLite database
engine = create_engine('sqlite:///covid_owid.db')

# Save DataFrame to SQL table
df.to_sql('covid_data', engine, if_exists='replace', index=False)

print("Data saved to SQLite database.")
