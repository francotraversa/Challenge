import requests
import pandas as pd
from bs4 import BeautifulSoup
API_KEY = "4345e868b91447eca420dffd73f64049"
URL = f"https://api.rawg.io/api/games?key={API_KEY}&page_size=5"

def obtener_datos_juegos():
    try:
        response = requests.get(URL)
        response.raise_for_status() 
        data = response.json()
        return data.get('results', [])
    except Exception as e:
        print(f"Error al consultar la API: {e}")
        return []

def procesar_juegos(lista_juegos):
    datos_procesados = []
    
    for juego in lista_juegos:
        req_minimos = "N/A"
        platforms = juego.get('platforms', [])
        
        if platforms:
            for p in platforms:
                if p['platform']['name'].lower() == 'pc':
                    requirements = p.get('requirements_en')
                    if requirements and 'minimum' in requirements:
                        raw_html = requirements['minimum']
                        req_minimos = BeautifulSoup(raw_html, "html.parser").get_text(separator=" ")
                    break
        
        game_info = {
            "Nombre del videojuego": juego.get('name'),
            "Rating": juego.get('rating'),
            "Fecha de lanzamiento": juego.get('released'),
            "Requerimientos mínimos": req_minimos
        }
        datos_procesados.append(game_info)
    
    return datos_procesados

def ejecutar_challenge():
    juegos_raw = obtener_datos_juegos()
    lista_final = procesar_juegos(juegos_raw)

    df = pd.DataFrame(lista_final)

    df.to_csv('videojuegos.csv', index=False, encoding='utf-8-sig')
    print("Archivo videojuegos.csv generado con éxito.")

if __name__ == "__main__":
    ejecutar_challenge()