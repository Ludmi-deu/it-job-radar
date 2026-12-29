import json

with open("data/avisos.json", encoding="utf-8") as archivo:
    avisos = json.load(archivo)

print("Cantidad:", len(avisos))
print("Campos del aviso:", list(avisos[0].keys()))
print("Atributos:", list(avisos[0]["attributes"].keys()))