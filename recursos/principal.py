# import pandas as pd

# from decouple import config


# df = pd.read_excel("../archivos/informacion-publica-respiratorias-nacional-hasta-20204005.xlsx")




# print(df.head())

# df.info() 

# print(df.isnull())

# print(df.groupby('departamento_nombre')['cantidad_casos'].sum())









import pandas as pd
from sqlalchemy import create_engine
from decouple import config

# Configuración
USER = config("USER")
PASSWORD = config("PASSWORD")
HOST = config("HOST")
PORT = config("PORT", cast=int) 
DATABASE = config("DATABASE")

# Se crea la conexión
engine = create_engine(f"mysql+mysqlconnector://{USER}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}")

# Leemos la tabla completa
df_bd = pd.read_sql_table("carreras", con=engine)

""" print("Datos leídos desde la base:")
print(df_bd.head())
print(df_bd.info()) """

#consulta simple
query = "SELECT nombre, duracion FROM carreras"
df_query = pd.read_sql_query(query, con=engine)

print(df_query.head())


