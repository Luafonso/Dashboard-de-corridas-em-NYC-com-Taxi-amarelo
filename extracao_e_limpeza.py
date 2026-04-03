# %% 
import pandas as pd 

df = pd.read_csv('data/yellow_tripdata_2015-01.csv')
df.head()


# %%

df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'])
df['tpep_dropoff_datetime'] = pd.to_datetime(df['tpep_dropoff_datetime'])

# %%

# %%

df['tempo_corrida'] = df['tpep_dropoff_datetime'] - df['tpep_pickup_datetime']
df['tempo_corrida_num'] = df['tempo_corrida']

# %%

df.isnull().sum()
df = df.dropna()
df.info()

# %%

soma = (df['fare_amount'] + df['extra'] + df['mta_tax'] + df['tip_amount'] 
        +  df['tolls_amount'] + df['improvement_surcharge'] )

# %%

regras_de_anomalia = (
    (df['trip_distance'] < 0) | (df['trip_distance'] > 5.0) |
    (df['passenger_count'] < 0) | (df['passenger_count'] > 4) |
    (df['fare_amount'] < 0) | (df['fare_amount'] > 100) |
    (df['tempo_corrida'] > pd.Timedelta(minutes=60)) | (df['tempo_corrida'] < pd.Timedelta(minutes=0)) |
    (df['total_amount'] != soma) |
    (df['dropoff_latitude'] < 40.4) | (df['dropoff_latitude'] > 41) |
    (df['dropoff_longitude'] < -74.3) | (df['dropoff_longitude'] > -73.6) |
    (df['tpep_pickup_datetime'] > '2025-01') | (df['tpep_pickup_datetime'] == '2024-12') | 
    (df['tpep_dropoff_datetime'] > '2025-01') | (df['tpep_dropoff_datetime'] == '2024-12') |
    (df['VendorID'] < 1) | (df['VendorID'] > 3)
)


# %%

df = df[~regras_de_anomalia]
df.head()

# %%
df.info()

# %%

total_trip = df['VendorID'].count()
total_trip

avg_distance = df['trip_distance'].mean()
avg_distance

avg_total_amount = df['total_amount'].mean()
avg_total_amount

avg_duration = df['tempo_corrida'].mean()
avg_duration

total_revenue = df['total_amount'].sum()
total_revenue

qtd_vendor1 = (df['VendorID'] == 1).sum()
qtd_vendor1

qtd_vendor2 = (df['VendorID'] == 2).sum()
qtd_vendor2

diferenca_qtd = qtd_vendor2 - qtd_vendor1
diferenca_qtd
# %%

df['tpep_pickup_datetime'] = df['tpep_pickup_datetime'].astype(str)
df['tpep_dropoff_datetime'] = df['tpep_dropoff_datetime'].astype(str)

# %%

metricas = {
    'total_trip': int(total_trip),
    'avg_distance': float(avg_distance),
    'avg_total_amount': float(avg_total_amount),
    'avg_duration': str(avg_duration),
    'total_revenue': float(total_revenue),
    'qtd_vendor1': int(qtd_vendor1),
    'qtd_vendor2': int(qtd_vendor2),
    'diferenca_qtd': int(diferenca_qtd)

}

# %%

import json

with open('data/metricas.json', 'w') as f:
    json.dump(metricas, f, indent=4)
# %%

df['tpep_pickup_datetime'] = df['tpep_pickup_datetime'].astype(str)
df['tpep_dropoff_datetime'] = df['tpep_dropoff_datetime'].astype(str)

# %%
df.head()
# %%

df = df.drop(['tempo_corrida'], axis=1)

# %%
df = df.drop(['tempo_corrida_num'], axis=1)

# %%

df.to_parquet('data/yellow_tripdata_2015-01_limpa.parquet')

# %%
