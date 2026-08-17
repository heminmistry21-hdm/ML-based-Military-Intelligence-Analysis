"""Generate a deterministic synthetic dataset for local demos and CI."""

from __future__ import annotations

import csv
import random
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT = PROJECT_ROOT / "data" / "sample_globalterrorismdb.csv"

LOCATIONS = [
    ("India", "South Asia", 20.59, 78.96),
    ("Kenya", "Sub-Saharan Africa", -0.02, 37.91),
    ("Colombia", "South America", 4.57, -74.30),
    ("France", "Western Europe", 46.23, 2.21),
    ("Indonesia", "Southeast Asia", -0.79, 113.92),
    ("Türkiye", "Middle East & North Africa", 38.96, 35.24),
]
ATTACK_TYPES = [
    "Armed Assault",
    "Bombing/Explosion",
    "Facility/Infrastructure Attack",
    "Hostage Taking",
]
WEAPONS = ["Firearms", "Explosives", "Incendiary", "Unknown"]
TARGETS = ["Business", "Government (General)", "Private Citizens & Property", "Transportation"]
GROUPS = ["Fictional Group A", "Fictional Group B", "Fictional Group C", "Unknown"]
FIELDS = [
    "iyear",
    "country_txt",
    "region_txt",
    "city",
    "latitude",
    "longitude",
    "attacktype1_txt",
    "weaptype1_txt",
    "targtype1_txt",
    "gname",
    "success",
    "suicide",
    "nkill",
    "nwound",
]


def main() -> None:
    random.seed(42)
    rows = []
    for year in range(2015, 2025):
        for index, (country, region, latitude, longitude) in enumerate(LOCATIONS):
            for incident in range(2):
                selector = year + index + incident
                rows.append(
                    {
                        "iyear": year,
                        "country_txt": country,
                        "region_txt": region,
                        "city": f"Synthetic City {index + 1}",
                        "latitude": round(latitude + random.uniform(-1.2, 1.2), 4),
                        "longitude": round(longitude + random.uniform(-1.2, 1.2), 4),
                        "attacktype1_txt": ATTACK_TYPES[selector % len(ATTACK_TYPES)],
                        "weaptype1_txt": WEAPONS[selector % len(WEAPONS)],
                        "targtype1_txt": TARGETS[(selector + incident) % len(TARGETS)],
                        "gname": GROUPS[(selector + index) % len(GROUPS)],
                        "success": int(selector % 5 != 0),
                        "suicide": int(selector % 13 == 0),
                        "nkill": selector % 6,
                        "nwound": (selector * 2 + incident) % 12,
                    }
                )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} synthetic rows to {OUTPUT}")


if __name__ == "__main__":
    main()

