"""Comprueba que las escenas Sentinel-1 y las capas auxiliares de data/ existen en el catálogo STAC
de Microsoft Planetary Computer. Uso: python scripts/verificar_escenas.py
Requiere: pip install pystac-client pandas
"""
from pathlib import Path

import pandas as pd
from pystac_client import Client

STAC = "https://planetarycomputer.microsoft.com/api/stac/v1"
DATA = Path(__file__).resolve().parents[1] / "data"


def verificar(coleccion, item_id, cliente):
    try:
        item = cliente.get_collection(coleccion).get_item(item_id)
    except Exception as e:  # noqa: BLE001
        return False, f"error: {e}"
    if item is None:
        return False, "no encontrado"
    p = item.properties
    detalle = p.get("datetime") or p.get("start_datetime")
    if "sat:relative_orbit" in p:
        detalle += f" | órbita {p['sat:relative_orbit']} {p.get('sat:orbit_state', '')}"
    return True, detalle


def main():
    cliente = Client.open(STAC)
    filas = []
    escenas = pd.read_csv(DATA / "escenas_sentinel1_izabal_2020.csv")
    for _, r in escenas.iterrows():
        filas.append((r["coleccion"], r["item_stac"], *verificar(r["coleccion"], r["item_stac"], cliente)))
    aux = pd.read_csv(DATA / "capas_auxiliares.csv")
    for _, r in aux.iterrows():
        filas.append((r["coleccion"], r["item_stac"], *verificar(r["coleccion"], r["item_stac"], cliente)))
    for col, iid, ok, det in filas:
        print(("OK   " if ok else "FALTA"), col, iid, "|", det)
    faltan = [f for f in filas if not f[2]]
    print(f"\n{len(filas) - len(faltan)} de {len(filas)} encontrados.")


if __name__ == "__main__":
    main()
