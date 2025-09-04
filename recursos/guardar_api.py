import pandas as pd
import requests
from sqlalchemy import create_engine
from decouple import config


# Configuración de la base de datos
USER = config("USER")
PASSWORD = config("PASSWORD")
HOST = config("HOST")
PORT = config("PORT", cast=int)
DATABASE = config("DATABASE")


engine = create_engine(f"mysql+mysqlconnector://{USER}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}")


# URL endpoint público
url = "https://cristian.gar.com.ar/carreras.php"
response = requests.get(url)


# Convierte JSON a DataFrame
data = response.json()
df = pd.DataFrame(data)


# Guardar en MySQL
df.to_sql("carreras", con=engine, if_exists="replace", index=False)




response = requests.get(url)


# Convertir JSON a DataFrame
data = response.json()
df = pd.DataFrame(data)


# Guardar en MySQL
df.to_sql("carreras", con=engine, if_exists="replace", index=False)


print("Datos guardados en la base.")