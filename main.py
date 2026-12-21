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

``ContainerCluster`` (cadbuildr-architecture) builds, lines, furnishes,
founds and roofs the boxes; this file arranges them. ``home/`` holds
what goes in each room and where the stair stands.

Run it with Play in CADbuildr Prototype, or ``python main.py``.
"""

from cadbuildr.foundation import show
from cadbuildr.architecture.container_cluster import ContainerCluster
from cadbuildr.architecture.containers import ISO_668, ROOF_PITCH, ContainerOpening as O
from cadbuildr.architecture.fitout import PIER_ABOVE_GRADE_EST
from cadbuildr.architecture.roofs import check_covering

from home import STAIR_STANDOFF, entrance_stair, room_items

BOX = ISO_668["1CC"]  # 20 ft, 6058 x 2438 x 2591
BOXES = 2  # side by side along Y; box 0 on the south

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

ROOMS = {
    (0, 0): "kitchen_living",
    (1, 0): "bath_bedroom",
    (0, 1): "bedroom",
    (1, 1): "living",
}


def build(openings=OPENINGS, levels=2, stair=True, roof=True, cutaway=False):
    """The home as one assembly; ``home.findings`` lists every check.
    ``cutaway`` leaves the box roof sheets, ceilings and roof off."""
    plinth = PIER_ABOVE_GRADE_EST  # boxes on the piers
    stair_findings = []

    def add_stair(cluster):
        if not stair:
            return 0.0
        st = entrance_stair(cluster, BOX, openings, levels, BOXES, plinth,
                            cluster.plans[(0, 0)].floor_top)  # fmt: skip
        stair_findings.extend(st.check())
        return STAIR_STANDOFF + st.width

    home = ContainerCluster(
        BOX, boxes=BOXES, levels=levels,
        openings={k: v for k, v in openings.items() if k[1] < levels},
        furnishings={k: (lambda xi, yi, r=r: room_items(r, xi, yi))
                     for k, r in ROOMS.items() if k[1] < levels},
        plinth=plinth, roof=roof, cutaway=cutaway, before_grade=add_stair,
        name="container_home",
    )  # fmt: skip
    findings = list(home.findings) + stair_findings
    if home.has_roof:
        findings.append(
            check_covering("trapezoidal_sheeting", ROOF_PITCH, "UK", "monopitch roof")
        )
    home.findings = findings
    return home


if __name__ == "__main__":
    home = build()
    print(*home.findings, sep="\n")
    show(home)
