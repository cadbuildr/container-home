"""The ground floor on its own with the roof sheets and ceilings left off,
so the fit-out shows from above: kitchen run, bathroom, sofa and table.

Run it with Play in CADbuildr Prototype, or ``python inside.py``.
"""

from cadbuildr.foundation import show

from main import OPENINGS, build

if __name__ == "__main__":
    ground = {k: v for k, v in OPENINGS.items() if k[1] == 0}
    home = build(ground, levels=1, stair=False, cutaway=True)
    print(*home.findings, sep="\n")
    show(home)
