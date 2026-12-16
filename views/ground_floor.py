"""3D view: the ground floor alone, ceilings and roof off, to see the fit-out."""
from cadbuildr.foundation import show

from main import OPENINGS, build

show(build({k: v for k, v in OPENINGS.items() if k[1] == 0}, levels=1, stair=False, cutaway=True))
