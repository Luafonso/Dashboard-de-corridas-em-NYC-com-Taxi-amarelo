import pandas as pd
import streamlit as st
import json


# Configuração da página 
st.set_page_config(
        page_title="Táxi amarelo em NYC",
        page_icon=":taxi:",
    
)


st.markdown("""
    <style>
    [data-testid="stMetricLabel"] {
        font-size: 60px;
    }
    
    [data-testid="stMetricValue"] {
        font-size: 30px;
    }
    </style>
""", unsafe_allow_html=True)

# Título do dashboard
st.title("Dashboard de Viagem em NYC com Táxi amarelo :taxi:")

# Carregar dados
@st.cache_data
def load_data():
    df = pd.read_parquet('data/yellow_tripdata_2015-01_limpa.parquet')
    return df.sample(n=100, random_state=42)

df = load_data()


# Visualizar dados
columns_fmt = {'total_amount':st.column_config.NumberColumn('total_amount', format='dollar'),
               'improvement_surcharge':st.column_config.NumberColumn('improvement_surcharge', format='dollar'),
               'tolls_amount':st.column_config.NumberColumn('tolls_amount', format='dollar'),
               'tip_amount':st.column_config.NumberColumn('tip_amount', format='dollar'),
               'mta_tax':st.column_config.NumberColumn('mta_tax', format='dollar'),
               'extra':st.column_config.NumberColumn('extra', format='dollar'),
               'fare_amount':st.column_config.NumberColumn('fare_amount', format='dollar'),
               'trip_distance': st.column_config.NumberColumn('trip_distance', format='%f miles')}


df['VendorID'] = df['VendorID'].astype(str)
df['payment_type'] = df['payment_type'].astype(str)
df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'])
df['tpep_dropoff_datetime'] = pd.to_datetime(df['tpep_dropoff_datetime'])
df = df.rename(columns={'VendorID': 'Taxista'})


with open('data/metricas.json', 'r') as f:
    metricas = json.load(f)


col1, col2, col3, col4 = st.columns(4)
col1.metric("Total de corridas: ", metricas['total_trip'], border=True, format='localized', width='stretch')
col2.metric("Distância média: ", f"{metricas['avg_distance']:.2f} mi", border=True)
col3.metric("Duração média: ", f"{metricas['avg_duration'][7:15]}", border=True)
col4.metric("Tárifa média: ", f"{metricas['avg_total_amount']:.2f}", format='dollar', border=True, width='content')


titulo3 = st.markdown("### Comparação entre quantidade de corridas")
frase = st.markdown("Como podemos ver o Taxista 2 fez mais corridas")
col5, col6 = st.columns(2)
col5.metric("Taxista 1: ", metricas['qtd_vendor1'], border=True, format='localized', delta=28595, delta_arrow='down', delta_color='red')
col6.metric("Taxista 2: ", metricas['qtd_vendor2'], border=True, format='localized', delta=28595, delta_arrow='up')

titulo2 = st.markdown("### Comparação de quantidade de corridas de cada taxista")
st.scatter_chart(df, x='trip_distance',  x_label='Distance in Miles' ,y='total_amount', y_label='Total amount in Dollar', color='Taxista')


# tentando criar um gráfico