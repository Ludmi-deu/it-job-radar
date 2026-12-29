import json
from datetime import datetime, timezone

with open("data/avisos.json", encoding="utf-8") as archivo:
    avisos = json.load(archivo)

def nombre(relacion):
    dato = (relacion or {}).get("data") or {}
    return dato.get("attributes", {}).get("name")

def nombres_tags(relacion):
    datos = (relacion or {}).get("data") or []
    return [t.get("attributes", {}).get("name") for t in datos]

limpios = []
for aviso in avisos:
    a = aviso["attributes"]
    fecha = a.get("published_at")
    if isinstance(fecha, (int, float)):
        fecha = datetime.fromtimestamp(fecha, tz=timezone.utc).date().isoformat()
    limpios.append({
        "id": aviso["id"],
        "titulo": a.get("title"),
        "categoria": a.get("category_name"),
        "modalidad_remota": a.get("remote_modality"),
        "paises": a.get("countries"),
        "salario_min": a.get("min_salary"),
        "salario_max": a.get("max_salary"),
        "publicado": fecha,
        "url": aviso["links"].get("public_url"),
        "seniority": nombre(a.get("seniority")),
        "modalidad": nombre(a.get("modality")),
        "tecnologias": nombres_tags(a.get("tags")),
    })

with open("data/avisos_limpios.json", "w", encoding="utf-8") as archivo:
    json.dump(limpios, archivo, ensure_ascii=False, indent=2)

print(json.dumps(limpios[0], ensure_ascii=False, indent=2))

from collections import Counter

conteo = Counter(t for aviso in limpios for t in aviso["tecnologias"])
print("Top 10:", conteo.most_common(10))
print("Seniority:", Counter(a["seniority"] for a in limpios))