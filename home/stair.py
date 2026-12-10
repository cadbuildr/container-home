"""Where this home's exterior stair stands: along the south facade, up to
the first upper-level south door of box 0, the landing in front of that
door with its far end flush with the west end (so it doubles as the
entrance canopy) and the flight running east."""

from cadbuildr.architecture.codes import stair_steps
from cadbuildr.architecture.containers import ContainerError
from cadbuildr.architecture.fitout import ExteriorStair

STAIR_STANDOFF = 150.0  # flight edge to the facade (estimate)


def upper_south_door(openings, levels):
    """(door, level): the first south door of box 0 above the ground."""
    for lv in range(1, levels):
        for op in openings.get((0, lv), []):
            if op.wall == "south" and op.kind == "door":
                return op, lv
    raise ContainerError("the stair needs a south door on an upper level of box 0")


def entrance_stair(asm, size, openings, levels, boxes, plinth, floor_top):
    """An IRC ``ExteriorStair`` up to the upper south door of box 0."""
    door, level = upper_south_door(openings, levels)
    L, W, H = size.length, size.width, size.height
    xd = -L / 2 + door.offset
    if xd > 0:
        raise ContainerError(
            "the stair lands west of its flight: put the upper south door in the "
            "west half of the box"
        )
    rise = plinth + level * H + floor_top
    landing = max(1200.0, 2 * (xd + L / 2), stair_steps(rise, "IRC", "house").landing)
    st = ExteriorStair(rise=rise, code="IRC", use="house", landing=landing,
                       reach=STAIR_STANDOFF)  # fmt: skip
    st.name.value = "exterior_stair"  # type: ignore[attr-defined]
    x_foot = -L / 2 + st.landing + st.run
    y = -boxes * W / 2 - STAIR_STANDOFF - st.width / 2
    asm.ground(st, at=(x_foot, y, 0.0), z_axis=(0.0, 0.0, 1.0), x_axis=(-1.0, 0.0, 0.0))
    return st
