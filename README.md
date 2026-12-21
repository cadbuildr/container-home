# Two-storey container home

A finished two-storey home from four ISO 20 ft shipping containers, built as
parametric CADbuildr code. Two boxes sit side by side and two more are stacked
on them, corner casting on corner casting.

![The finished home](images/iso.png)

[Open in CADbuildr](https://hub.cadbuildr.com/prototype?repo=cadbuildr/container-home@main) ·
[Project on the Hub](https://hub.cadbuildr.com/projects/cadbuildr/container-home)

## What's in it

- **Boxes:** four ISO 668 1CC containers at their real sizes, with corner
  castings and corrugated walls.
- **Foundation:** concrete piers on spread footings under every ground casting.
- **Openings:** glazed windows with sills and an entrance door, set in
  steel-framed openings; framed passages join the two boxes on each level. The
  library refuses to cut more than half of a wall.
- **Fit-out:** insulation and board lining, a kitchen run, a bathroom (WC,
  basin, shower), beds, sofas and tables at their catalogue sizes.
- **Stair:** an external steel stair with grating treads up to the upper
  door, with IRC risers, goings and guards, and a landing over the entrance.
- **Roof:** a 5° monopitch in trapezoidal sheet, with flashings, a half-round
  gutter and downpipes.

![Ground-floor plan with the fit-out](images/inside.png)

`inside.py` shows the ground floor with the upper boxes and roof removed.

## Run it

Open the project in CADbuildr Prototype and press Play, or locally:

```bash
pip install -e .
python main.py      # the home
python inside.py    # ground floor, roof off, to see the fit-out
```

`main.py` prints the code checks (stair, guards, roof pitch, opening sizes)
before it shows the model. Change `OPENINGS` to move doors and windows,
`ROOMS` to swap what each box holds, or call `build(stair=False, roof=False)`.

## How it's built

The library gives reusable blocks; this project arranges them into the home.

- **From `cadbuildr-architecture`:** `ContainerCluster`, which places the
  boxes side by side and stacked, lines them, glazes the openings, furnishes
  them and checks them; the ISO box with its cargo doors (`build_shell`), the opening types (`ContainerOpening.door / window /
  passage`, framed in steel, at most half a wall), the casting-on-casting
  stacking rule (`stack_origin`), the lining, glazing and fit-out placement
  (`line_shell`, `fill_openings`, `furnish`), the catalogue items (kitchen
  run, WC, basin, shower, beds, sofas, tables), the piers (`pier_foundation`),
  the steel stair (`ExteriorStair`) and the monopitch roof (`mono_roof`).
- **In this project:** `main.py` holds the arrangement (the `OPENINGS`
  table, which room each box is) and `build()`, which hands them to
  `ContainerCluster` and adds the stair and roof. `home/rooms.py` says what goes in each room and where;
  `home/stair.py` stands the stair on the south facade under the upper door.

## Built with

[`cadbuildr-architecture`](https://github.com/cadbuildr/architecture) v0.3.0 and
[`cadbuildr-foundation`](https://github.com/cadbuildr/foundation).

MIT licensed.
