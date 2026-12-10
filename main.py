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

The library gives the blocks; this file arranges them. ``home/`` holds
what goes in each room and where the stair stands.

Run it with Play in CADbuildr Prototype, or ``python main.py``.
"""

from cadbuildr.foundation import Assembly, show
from cadbuildr.architecture.codes import Finding
from cadbuildr.architecture.containers import (
    ISO_668,
    ROOF_PITCH,
    ContainerOpening as O,
    build_shell,
    fill_openings,
    furnish,
    grade_pad,
    line_shell,
    mono_roof,
    pier_foundation,
    stack_origin,
)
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
    home = Assembly()
    home.name.value = "container_home"
    plinth = PIER_ABOVE_GRADE_EST  # boxes on the piers
    findings = []

    # boxes: side by side, then stacked casting on casting
    plans = []
    for level in range(levels):
        for b in range(BOXES):
            plan = build_shell(
                home, BOX, origin=stack_origin(BOX, b, level, BOXES, plinth),
                openings=openings.get((b, level), []), tag=f"_{b}_{level}",
                roof_sheet=not cutaway)  # fmt: skip
            plan.key = (b, level)
            plans.append(plan)
            _, y, z = plan.origin
            findings += [Finding(f"box at {y:.0f}/{z:.0f}: {f.item}", f.value, f.limit,
                                 f.ok, f.source) for f in plan.findings]  # fmt: skip

    pier_foundation(home, BOX, BOXES, plinth)

    # fit-out: lining, windows and doors in the openings, then each room
    for plan in plans:
        inner = line_shell(home, plan, ceiling=not cutaway)
        fill_openings(home, plan)
        xi, yi = BOX.length / 2 - inner, BOX.width / 2 - inner
        furnish(home, plan, room_items(ROOMS[plan.key], xi, yi), inner)

    south_extra = 0.0
    if stair:
        st = entrance_stair(home, BOX, openings, levels, BOXES, plinth,
                            plans[0].floor_top)  # fmt: skip
        south_extra = STAIR_STANDOFF + st.width
        findings += st.check()
    grade_pad(home, BOX, BOXES, south_extra)

    if roof and not cutaway:
        mono_roof(home, BOX, BOXES, plinth + levels * BOX.height)
        findings.append(
            check_covering("trapezoidal_sheeting", ROOF_PITCH, "UK", "monopitch roof")
        )
    home.findings = findings
    return home


if __name__ == "__main__":
    home = build()
    print(*home.findings, sep="\n")
    show(home)
