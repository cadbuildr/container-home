"""What goes in each room, in the box frame (x along the box from its
centre, y across; ``xi`` / ``yi`` are the lined room's half sizes).

Each entry is what ``containers.furnish`` takes: ``(item, wall, s)`` with
the item's back on that wall at ``s`` along it, ``(item, "table", (x,
y))`` for a free-standing table, or ``("partition", x, (gap y0, y1))``."""

from cadbuildr.architecture.fitout import (
    BasinSet,
    Bed,
    DiningTable,
    KitchenRun,
    Shower,
    Sofa,
    WC,
)

ROOM_NAMES = ("kitchen_living", "bath_bedroom", "bedroom", "living")


def room_items(room: str, xi: float, yi: float) -> list:
    """The fit-out of one room of this home."""
    table_x = xi - 880.0 - 500.0 - 375.0  # sofa depth + walkway + half table
    if room == "kitchen_living":
        k = KitchenRun(units=4)
        return [
            (k, "N", -xi + k.length / 2),
            (Sofa(), "E", 0.0),
            (DiningTable(), "table", (table_x, 0.0)),
        ]
    if room == "bath_bedroom":
        # shower and WC on the west end, basin by the partition that
        # closes the bathroom off, bed against the east end
        return [
            (Shower(), "W", yi - 450.0),
            (WC(), "W", -350.0),
            (BasinSet(), "S", -xi + 1450.0),
            (Bed(), "E", 0.0),
            ("partition", -xi + 2100.0, (-yi + 100.0, -yi + 950.0)),
        ]
    if room == "bedroom":
        return [(Bed(), "N", xi - 1300.0)]
    if room == "living":
        return [(Sofa(), "E", 0.0), (DiningTable(), "table", (table_x, 0.0))]
    raise ValueError(f"room must be one of {ROOM_NAMES}, got {room!r}")
