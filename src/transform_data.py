import pandas as pd
from pathlib import Path
import json

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# caminho do arquivo JSON
path_name = Path(__file__).parent.parent / 'data' / 'weather_data.json'

columns_to_drop = ['weather', 'weather_icon', 'sys.type']
columns_names_to_rename = {
        "base": "base",
        "visibility": "visibility",
        "dt": "datetime",
        "timezone": "timezone",
        "id": "city_id", 
        "name": "city_name",
        "cod": "code",
        "coord.lon": "longitude",
        "coord.lat": "latitude",
        "main.temp": "temperature",
        "main.feels_like": "feels_like",
        "main.temp_min": "temp_min",
        "main.temp_max": "temp_max",
        "main.pressure": "pressure",
        "main.humidity": "humidity",
        "main.sea_level": "sea_level",
        "main.grnd_level": "grnd_level",
        "wind.speed": "wind_speed",
        "wind.deg": "wind_deg",
        "wind.gust": "wind_gust",
        "clouds.all": "clouds", 
        "sys.type": "sys_type",                 
        "sys.id": "sys_id",                
        "sys.country": "country",                
        "sys.sunrise": "sunrise",                
        "sys.sunset": "sunset",
        # weather_id, weather_main, weather_description 
    }

# cria um DataFrame a partir do arquivo JSON
def create_dataframe(path_name:str) -> pd.DataFrame:
    logging.info("-> Criando DataFrame do arquivo JSON...")
    path = path_name
    
    # verifica se o arquivo existe
    if not path.exists():
        raise FileNotFoundError(f"Arquivo nao encontrado: {path}")
    
    # abre o arquivo JSON e cria um DataFrame a partir dos dados
    with open(path) as f:
        data = json.load(f)
    
    # normaliza os dados JSON
    df = pd.json_normalize(data)
    
    logging.info(f"\n DataFrame criado com {len(df)} linha(s)")
    return df

#  normaliza a coluna 'weather' do DataFrame, criando novas colunas para cada atributo do dicionário contido na lista da coluna 'weather'.
def normalize_weather_columns(df:pd.DataFrame) -> pd.DataFrame:
    # verifica se a coluna 'weather' existe no DataFrame
    df_weather = pd.json_normalize(df['weather'].apply(lambda x:x[0]))
    
    # renomeia as colunas do DataFrame df_weather para evitar conflitos de nomes com as colunas do DataFrame df
    df_weather = df_weather.rename(columns={
        'id': 'weather_id',
        'main': 'weather_main',
        'description': 'weather_description',
        'icon': 'weather_icon'
    })
    
    # concatena o DataFrame df_weather com o DataFrame df, criando novas colunas para cada atributo do dicionário contido na lista da coluna 'weather'
    df = pd.concat([df, df_weather], axis=1)
    
    logging.info(f"Coluna 'weather' normalizada - {len(df.columns)} colunas")
    return df

def drop_columns(df: pd.DataFrame, columns_names:list[str]) -> pd.DataFrame:
    logging.info(f"-> Removendo colunas {columns_names} do DataFrame...")
    df = df.drop(columns=columns_names)
    
    logging.info(f"Colunas {columns_names} removidas - {len(df.columns)} colunas")
    
    return df

def rename_columns(df: pd.DataFrame, columns_names:dict[str, str]) -> pd.DataFrame:
    logging.info(f"-> Renomeando colunas do DataFrame...")
    df = df.rename(columns=columns_names)
    
    logging.info(f"Colunas renomeadas - {len(df.columns)} colunas")
    
    return df

