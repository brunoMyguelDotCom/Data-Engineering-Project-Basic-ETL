import requests
import json
from pathlib import Path

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# extracao os dados 
def extract_weather_data(url:str) -> list:
    
    # guarda o dado extraido da url
    response = requests.get(url)
    # converte os dados para uma biblioteca do python
    data = response.json()
    
    if response.status_code != 200:
        logging.error("Erro na requisicao")
        return[]

    if not data: 
        logging.warn("Nenhum dado retornado")
        return[] 
    
    output_path = 'data/weather_data.json'
    output_dir = Path(output_path).parent
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # fecha o arquivo automaticamente
    with open(output_path, 'w') as f:
        json.dump(data, f, indent=4)

    logging.info(f"Arquivo salvo em {output_path}")
    return data
