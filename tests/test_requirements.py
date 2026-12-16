"""Checks for requirements/requirements.csv: the code checks main.build() runs."""
import csv
from pathlib import Path

import pytest

from main import build

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def findings():
    return build().findings


def failing(findings, *words):
    hits = [f for f in findings if all(w in f.item for w in words)]
    assert hits, f"no check on {words}"
    return [str(f) for f in hits if f.ok is False]


def test_hom_002_internal_width(findings):
    assert not failing(findings, "internal width")


def test_hom_003_openings_per_wall(findings):
    assert not failing(findings, "wall openings")


def test_hom_004_opening_frames(findings):
    assert not failing(findings, "frame")


def test_hom_007_risers_and_goings(findings):
    assert not failing(findings, "riser") and not failing(findings, "going")


def test_hom_008_stair_width_and_guards(findings):
    assert not failing(findings, "flight width")
    assert not failing(findings, "guard")


def test_hom_009_roof_pitch(findings):
    assert not failing(findings, "roof pitch")


def test_every_check_passes(findings):
    assert not [str(f) for f in findings if f.ok is False]


def test_requirements_file_is_well_formed():
    with open(ROOT / "requirements" / "requirements.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    ids = [r["id"] for r in rows]
    assert len(ids) == len(set(ids))
    for r in rows:
        assert "shall" in r["statement"]
        assert r["method"] in {"test", "analysis", "inspection", "demonstration"}
        assert not r["parent"] or r["parent"] in ids
