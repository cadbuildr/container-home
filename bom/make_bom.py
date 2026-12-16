"""Write bom/bom.csv from the model.

Every line comes from the assembly through cadbuildr-bom: quantities are
counted, and descriptions, standards and stock come from the library blocks
that made each part. DESCRIBED names the parts the library does not describe
yet. Run it after changing the design and commit the CSV with the change
(tests/test_bom.py fails while it is stale):

    pip install "cadbuildr-bom @ git+https://github.com/cadbuildr/bom@v0.3.0"
    python bom/make_bom.py
"""
from __future__ import annotations

import csv
import io
import re
import sys
from pathlib import Path

from cadbuildr.bom import build_bom

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from main import build  # noqa: E402

BOM_CSV = ROOT / "bom" / "bom.csv"
COLUMNS = ["find_number", "part_number", "description", "quantity", "unit", "make", "standard", "notes"]

# Parts the library does not describe yet, by "<parent>/<name>" (the parent
# without its _<n> suffix) -> (description, make).
DESCRIBED = {
    "kitchen_run/carcasses": ("Kitchen carcasses (IKEA METOD run)", "buy"),
    "kitchen_run/worktop": ("Kitchen worktop", "buy"),
    "kitchen_run/sink_tap_handles": ("Kitchen sink tap", "buy"),
    "container_home/door_hardware": ("Cargo door locking bars and handles, one set per box", "buy"),
    "bed/duvet": ("Duvet", "buy"),
    "bed/mattress": ("Mattress", "buy"),
    "bed/frame": ("Bed frame", "buy"),
    "container_home/embed_plates": ("Embed plate, pier top under a corner casting", "make"),
    "shower/enclosure": ("Shower enclosure", "buy"),
    "shower/tray": ("Shower tray", "buy"),
    "shower/riser_kit": ("Shower riser kit", "buy"),
    "basin_set/tap": ("Basin tap", "buy"),
    "glazed_window/frame": ("Window frame", "buy"),
    "glazed_window/glass": ("Window glazing unit", "buy"),
    "entrance_door/frame": ("Entrance door frame", "buy"),
    "entrance_door/leaf": ("Entrance door leaf", "buy"),
    "entrance_door/lever": ("Entrance door lever handle", "buy"),
    "entrance_door/vision_panel": ("Entrance door vision panel", "buy"),
    "container_home/grade": ("Graded gravel pad (site work)", "make"),
    "container_home/lining": ("Insulation and board lining, one set per box", "make"),
    "container_home/partition": ("Partition wall, bathroom", "make"),
    "container_home/roof_flashings": ("Roof flashings", "make"),
    "exterior_stair/pads": ("Stair foot pads", "make"),
    "exterior_stair/steel": ("Stair steelwork: stringers, landing frame, guards", "make"),
    "exterior_stair/treads": ("Stair treads, steel grating", "buy"),
}
# The ISO boxes come out as unnamed shell panels ("part"); they are one line,
# counted from the model's own ISO 668 checks (one per box).
BOX = ("Shipping container, ISO 668 1CC (20 ft)", "ISO 668")


def _clean(text: str) -> str:
    text = re.sub(r",? ?color=#[0-9a-fA-F]{6}", "", text)
    return re.sub(r"(\d+\.\d)\d+", r"\1", text).replace("()", "").strip()


def _parent(row) -> str:
    parts = row.example_path.split("/")
    return re.sub(r"_\d+$", "", parts[-2]) if len(parts) > 1 else ""


def rows() -> list[dict]:
    home = build()
    lines: dict[tuple, dict] = {}

    def add(description, quantity, make, standard="", notes=""):
        line = lines.setdefault(
            (description, standard),
            {"description": description, "quantity": 0, "unit": "ea", "make": make, "standard": standard, "notes": notes},
        )
        line["quantity"] += quantity

    boxes = sum(1 for f in home.findings if f.item.endswith("internal width"))
    add(BOX[0], boxes, "buy", BOX[1], "modelled as shell panels; counted from the ISO 668 checks")
    for row in build_bom(home).rows:
        if row.designation:
            add(_clean(row.designation), row.quantity, "buy" if row.standard else "make", row.standard or "")
        elif row.name == "part":
            continue  # a panel of an ISO box: the box line
        elif f"{_parent(row)}/{row.name}" in DESCRIBED:
            description, make = DESCRIBED[f"{_parent(row)}/{row.name}"]
            add(description, row.quantity, make)
        else:
            add(row.name.replace("_", " "), row.quantity, "make", notes="not described yet")
    out = sorted(lines.values(), key=lambda r: (r["make"], r["standard"] == "", r["standard"], r["description"]))
    for i, r in enumerate(out, start=1):
        r["find_number"] = i
        r["part_number"] = f"CH-{i:03d}"
    return out


def render() -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows())
    return buf.getvalue()


if __name__ == "__main__":
    BOM_CSV.write_text(render())
    print(f"wrote {BOM_CSV.relative_to(ROOT)}")
