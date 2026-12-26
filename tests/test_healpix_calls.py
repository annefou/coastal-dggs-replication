"""Guard the notebooks against healpix-geo mistakes that raise nothing (see DISCOVERY.md)."""

import ast
from pathlib import Path

import pytest

NOTEBOOKS = sorted((Path(__file__).parents[1] / "notebooks").glob("*.py"))
CONVERSIONS = {"lonlat_to_healpix", "healpix_to_lonlat"}


def conversion_calls(source: str) -> list[ast.Call]:
    return [n for n in ast.walk(ast.parse(source))
            if isinstance(n, ast.Call) and getattr(n.func, "attr", None) in CONVERSIONS]


def problems(source: str) -> list[str]:
    found = []
    for call in conversion_calls(source):
        kwargs = {k.arg: k.value for k in call.keywords}
        ellipsoid = kwargs.get("ellipsoid")
        if not (isinstance(ellipsoid, ast.Constant) and ellipsoid.value == "WGS84"):
            found.append(f"line {call.lineno}: ellipsoid is not \"WGS84\"")
        if "level" in kwargs:
            found.append(f"line {call.lineno}: the parameter is depth, not level")
        if call.func.attr == "healpix_to_lonlat" and "> 180" not in source:
            found.append(f"line {call.lineno}: longitude in [0, 360) is never wrapped")
    return found


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda p: p.name)
def test_notebook_calls_are_safe(path):
    assert problems(path.read_text()) == []


def test_analysis_is_actually_checked():
    assert any(conversion_calls(p.read_text()) for p in NOTEBOOKS)


@pytest.mark.parametrize("bad", [
    "nested.lonlat_to_healpix(x, y, 10)",
    "nested.lonlat_to_healpix(x, y, 10, ellipsoid='wgs84')",
    "nested.lonlat_to_healpix(x, y, level=10, ellipsoid='WGS84')",
    "nested.healpix_to_lonlat(c, 10, ellipsoid='WGS84')",
])
def test_guard_catches(bad):
    assert problems(bad)
