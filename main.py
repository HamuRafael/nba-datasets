import pandas as pd
import sqlite3




conexao = sqlite3.connect("nba.sqlite")


query = "SELECT name FROM sqlite_master WHERE type='table';"

tabelas = pd.read_sql_query(query, conexao)
print("Tabelas encontradas no banco de dados:")
print(tabelas)

conexao.close()