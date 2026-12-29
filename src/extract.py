import json
from pathlib import Path
import requests

URL = "https://www.getonbrd.com/api/v0/search/jobs"

def extraer(busqueda):
    avisos, pagina = [], 1
    while True:
        params = {"query": busqueda, "page": pagina, "per_page": 100,
                  "expand[]": ["tags", "seniority", "modality"]}
        respuesta = requests.get(URL, params=params, timeout=30)
        respuesta.raise_for_status()
        datos = respuesta.json()
        avisos.extend(datos["data"])
        if pagina >= datos["meta"]["total_pages"]:
            return avisos
        pagina += 1

if __name__ == "__main__":
    avisos = extraer("python")
    Path("data").mkdir(exist_ok=True)
    with open("data/avisos.json", "w", encoding="utf-8") as archivo:
        json.dump(avisos, archivo, ensure_ascii=False, indent=2)
    print(f"Se guardaron {len(avisos)} avisos")