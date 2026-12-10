"""This home's own pieces: what goes in each room and where the stair
stands. The reusable blocks (boxes, openings, fit-out items, piers, stair,
roof) come from ``cadbuildr.architecture``."""

from .rooms import room_items
from .stair import STAIR_STANDOFF, entrance_stair

__all__ = ["STAIR_STANDOFF", "entrance_stair", "room_items"]
