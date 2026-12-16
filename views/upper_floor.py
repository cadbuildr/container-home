"""3D view: both levels with the roof off, to see the upper rooms and the stair landing."""
from cadbuildr.foundation import show

from main import build

show(build(cutaway=True))
