"""Two-storey container home: four ISO 20 ft boxes, two side by side and
two stacked casting on casting (the ISO 668 S x P spacing lines up the
fittings), finished as a dwelling.

- Concrete piers on spread footings under every ground casting.
- Cargo doors with locking bars kept on the east ends.
- Glazed windows with sills and an entrance door set in steel-framed
  openings, inside the 50 % per-wall limit; framed passages join
  the two boxes on each level.
- Insulation + board lining, a kitchen run (IKEA METOD),
  bathroom (Roca WC, Ideal Standard basin, Monza shower),
  beds, sofas and tables at their catalogue sizes.
- An external steel stair (IRC risers / goings / guards, grating
  treads) up to the upper south door, landing over the entrance.
- A 5 deg monopitch roof in Falk 1000/32 trapezoidal sheet with
  flashings, a half-round gutter and downpipes.

Run it with Play in CADbuildr Prototype, or ``python main.py``.
"""

from cadbuildr.foundation import show
from cadbuildr.architecture.containers import ContainerHome, ContainerOpening as O

OPENINGS = {
    # ground: entrance under the stair landing, living window, passage north
    (0, 0): [O.door(700), O.window(4800), O.passage(3029, wall="north")],
    # ground north box: passage, bedroom window, small bathroom window
    (1, 0): [O.passage(3029, wall="south"), O.window(1800, wall="north"),
             O.window(5000, wall="north", width=600, height=600, sill=1400)],
    # upper: door onto the stair landing, bedroom window, passage north
    (0, 1): [O.door(700), O.window(3800, width=1500), O.passage(3029, wall="north")],
    (1, 1): [O.passage(3029, wall="south"), O.window(3000, wall="north", width=1500)],
}  # fmt: skip

home = ContainerHome(
    "1CC",
    boxes=2,
    levels=2,
    openings=OPENINGS,
    foundation=True,
    fitout=True,
    stair=True,
    roof="mono",
)

if __name__ == "__main__":
    print(*home.check(), sep="\n")
    show(home)
