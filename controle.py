"""Contrôle local de la répartition des réponses HTTP d'un rapport."""
import csv
from decimal import Decimal
from pathlib import Path

with Path(__file__).with_name("reponses.csv").open(encoding="utf-8") as f:
    lignes = list(csv.DictReader(f))
parts = [Decimal(r["part_pourcent"]) for r in lignes]
if any(not 0 <= x <= 100 for x in parts) or abs(sum(parts) - 100) > Decimal("0.02"):
    raise ValueError("Vérifier les pourcentages et les lignes manquantes")
for ligne, part in zip(lignes, parts):
    print(f"HTTP {ligne['code']}  {part:.2f} %")
