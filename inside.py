"""The ground floor on its own with the roof sheets and ceilings left off,
so the fit-out shows from above: kitchen run, bathroom, sofa and table."""

from cadbuildr.foundation import show
from cadbuildr.architecture.containers import ContainerHome

from main import OPENINGS

ground = {k: v for k, v in OPENINGS.items() if k[1] == 0}
show(ContainerHome("1CC", boxes=2, levels=1, openings=ground, foundation=True, fitout=True, cutaway=True))
