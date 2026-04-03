# Dashboard de Viagem em NYC com Táxi amarelo 

Projeto tem o intuito de sem um ETL simples de um arquivo CSV sobre corridas em táxis amarelos em 2025-01. Onde se através de um arquivo CSV se faz uma limpeza de dados baseado em regras de anomalia, e com isso faz métricas e salvo o dataframe limpo em parquet.

## Extração :game_die: 

Contem extração de um arquivo CSV de corrida de taxi amarelo em NYC.

## Limpeza :broom:

Onde foi feito limpeza para a retirada de valores negativos, corridas com distância maior que 5 milhas, dados discrepantes e muito mais.
E algumas métricas,`Total de viagem`,`Média da duração das corridas`,`A média do valor das corridas`, etc.

## Visualização :bar_chart:

Onde mostra os dados das métricas criadas e um gráfico de comparação com a distância de viagem com o valor da corrida de acordo com cada taxista.

## Dados

Devido aos dados CSV serem grandes aqui está o link para download dos dados CSV: https://www.kaggle.com/datasets/elemento/nyc-yellow-taxi-trip-data

Após isso coloque esses dados em uma pasta `data/` com isso o código funcionará normalmente.



